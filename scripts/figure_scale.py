"""Shared, timeout-resilient runner for book figure regeneration.

This module is the single entry point for every ``chapter_XX/figures/
generate_figures.py`` script.  It provides:

* a preset table (``smoke`` / ``quick`` / ``book``),
* a per-figure registry of top-level, picklable jobs,
* source-hashed cache keys so algorithm edits cannot reuse stale data,
* per-seed NPZ (or PNG) chunks on disk with resume and ``--refresh``,
* a ``ProcessPoolExecutor`` whose workers keep BLAS single-threaded,
* a small tracked JSON manifest (``config/figure_settings.json``), and
* a staging gate: ``book`` runs (and any run with ``--stage``) write candidate
  PNGs under ``.cache/staged/``; only ``--apply`` (after human review)
  replaces the committed PNG.

Run directly for cross-chapter operations::

    python scripts/figure_scale.py --list
    python scripts/figure_scale.py --chapter 12 --scale book --only ch12.random_walk
    python scripts/figure_scale.py --chapter 12 --scale book --apply
    python scripts/figure_scale.py --audit

Generators normally delegate from their own ``main``::

    from scripts.figure_scale import run_chapter
    run_chapter(12, FIGURES, scale="quick")
"""

from __future__ import annotations

import argparse
import hashlib
import importlib
import inspect
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

# Worker processes must not oversubscribe BLAS.  Set before numpy is imported.
for _thread_var in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ.setdefault(_thread_var, "1")

import numpy as np  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))  # chapter packages when run as a script
MANIFEST_PATH = REPO_ROOT / "config" / "figure_settings.json"
LOCK_PATH = REPO_ROOT / "config" / ".figure_settings.lock"
SCALES: tuple[str, ...] = ("smoke", "quick", "book")
DEFAULT_JOBS = min(os.cpu_count() or 1, 8)


@dataclass(frozen=True)
class FigureSpec:
    """Description of one reproducible figure.

    Attributes:
        id: Stable registry key, e.g. ``"ch12.random_walk"``.
        chapter: Book chapter number (also the generator directory).
        compute: Dotted path to a top-level callable.  In ``array`` mode it is
            called as ``compute(seed=s, **settings)`` and returns a dict of
            arrays; in ``image`` mode it is called as
            ``compute(seed=s, save_path=path, **settings)`` and writes a PNG.
        presets: ``scale -> kwargs`` mapping for smoke/quick/book.
        outputs: PNG filenames written into ``chapter_XX/figures/``.
        mode: ``"array"`` (data then plot), ``"image"`` (legacy plot call) or
            ``"asset"`` (preserve a committed PNG whose original settings are
            no longer reproducible).
        fidelity: ``"book"`` if a printed setting exists, else ``"illustrative"``.
        source: Citation or reason for the fidelity label.
        seeds: Seeds used at book scale (per-seed settings are divided so the
            total number of runs matches the printed value).
        seed_arg: Keyword through which the seed is passed to ``compute``.
        plot: Dotted path to a plotter called as
            ``plot(data, paths, settings, spec)`` after aggregation.
        source_files: Repo-relative source files hashed into the cache key.
        label: Human-readable figure title used in logs.
    """

    id: str
    chapter: int
    compute: str
    presets: Mapping[str, Mapping[str, Any]]
    outputs: tuple[str, ...]
    mode: str = "array"
    fidelity: str = "illustrative"
    source: str = ""
    seeds: tuple[int, ...] = (0,)
    seed_arg: str = "seed"
    plot: str | None = None
    source_files: tuple[str, ...] = ()
    label: str = ""

    def resolved(self, scale: str) -> dict[str, Any]:
        """Return settings for ``scale`` (unknown settings stay untouched)."""
        if scale not in SCALES:
            raise ValueError(f"unknown scale {scale!r}; choose from {SCALES}")
        settings = dict(self.presets.get(scale, self.presets.get("quick", {})))
        seeds = settings.pop("seeds", None)
        if seeds is not None:
            settings["_seeds"] = tuple(int(s) for s in seeds)
        return settings

    def seeds_for(self, scale: str) -> tuple[int, ...]:
        """Seeds for a scale; book uses the explicit list, others a single seed."""
        if scale != "book":
            return (0,)
        settings = self.presets.get(scale, {})
        raw = settings.get("seeds", self.seeds)
        return tuple(int(s) for s in raw) or (0,)

    def settings_for_seed(self, scale: str) -> dict[str, Any]:
        """Settings passed to a single worker (``seeds`` key removed)."""
        settings = self.resolved(scale)
        settings.pop("_seeds", None)
        return settings

    def figures_dir(self) -> Path:
        """Directory holding the committed PNGs for this chapter."""
        return REPO_ROOT / f"chapter_{self.chapter:02d}" / "figures"

    def cache_dir(self) -> Path:
        """Git-ignored directory holding cached chunks and staged candidates."""
        return self.figures_dir() / ".cache" / self.id

    def default_source_files(self) -> tuple[str, ...]:
        """Source files hashed by default for this figure."""
        module_path = self.compute.rsplit(".", 1)[0].replace(".", "/") + ".py"
        files = [
            module_path,
            f"chapter_{self.chapter:02d}/figures/generate_figures.py",
            f"chapter_{self.chapter:02d}/solution.py",
            "scripts/figure_scale.py",
        ]
        if self.plot:
            files.append(self.plot.rsplit(".", 1)[0].replace(".", "/") + ".py")
        return tuple(dict.fromkeys(files + list(self.source_files)))


REGISTRY: dict[str, FigureSpec] = {}


def register_spec(spec: FigureSpec) -> FigureSpec:
    """Register a figure spec (called at import time by each generator)."""
    REGISTRY[spec.id] = spec
    return spec


def _load_module(dotted: str):
    """Import a module from a dotted callable path."""
    module, _, name = dotted.rpartition(".")
    return getattr(importlib.import_module(module), name)


def _callable(dotted: str):
    """Resolve a dotted path to a top-level callable."""
    fn = _load_module(dotted)
    if not callable(fn):
        raise TypeError(f"{dotted!r} is not callable")
    return fn


def _accepted_kwargs(fn, kwargs: Mapping[str, Any]) -> dict[str, Any]:
    """Keep only keyword arguments accepted by ``fn`` (legacy plot helpers)."""
    try:
        signature = inspect.signature(fn)
    except (TypeError, ValueError):
        return dict(kwargs)
    if any(p.kind is inspect.Parameter.VAR_KEYWORD for p in signature.parameters.values()):
        return dict(kwargs)
    return {k: v for k, v in kwargs.items() if k in signature.parameters}


def _sha256_files(paths: Iterable[str]) -> str:
    """Stable hash of the contents of a list of source files."""
    h = hashlib.sha256()
    for rel in sorted(set(paths)):
        path = REPO_ROOT / rel
        h.update(rel.encode("utf-8"))
        if path.exists():
            h.update(path.read_bytes())
        else:
            h.update(b"<missing>")
    return h.hexdigest()


def cache_key(spec: FigureSpec, scale: str) -> str:
    """Cache key = figure id + settings + seeds + source hash.

    The source hash covers the compute/plot modules, the generator, the chapter
    solution and this runner, so an algorithm edit can never reuse stale data.
    """
    payload = {
        "id": spec.id,
        "scale": scale,
        "settings": spec.settings_for_seed(scale),
        "seeds": list(spec.seeds_for(scale)),
        "mode": spec.mode,
        "outputs": list(spec.outputs),
        "source_sha256": _sha256_files(spec.default_source_files()),
    }
    blob = json.dumps(payload, sort_keys=True, default=str).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()[:16]


def _atomic_write(path: Path, data: bytes) -> None:
    """Write bytes atomically so interrupted runs never leave partial files."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + f".tmp.{os.getpid()}")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def _chunk_path(spec: FigureSpec, scale: str, key: str, seed: int) -> Path:
    suffix = ".png" if spec.mode == "image" else ".npz"
    return spec.cache_dir() / key / f"seed_{seed}{suffix}"


def _init_worker() -> None:
    """Executor initializer: keep native threads at one per worker process."""
    for var in (
        "OMP_NUM_THREADS",
        "OPENBLAS_NUM_THREADS",
        "MKL_NUM_THREADS",
        "NUMEXPR_NUM_THREADS",
    ):
        os.environ[var] = "1"


def compute_chunk(task: tuple[dict, str, int, str, bool]) -> str:
    """Top-level (picklable) worker: compute one seed's chunk, cache it, return path.

    Args:
        task: ``(spec_dict, scale, seed, key, refresh)``.

    Returns:
        Absolute path of the cached chunk.
    """
    spec_dict, scale, seed, key, refresh = task
    spec = FigureSpec(**spec_dict)
    path = _chunk_path(spec, scale, key, seed)
    if path.exists() and not refresh:
        return str(path)

    settings = spec.settings_for_seed(scale)
    path.parent.mkdir(parents=True, exist_ok=True)
    if spec.mode == "image":
        fn = _callable(spec.compute)
        args = dict(settings)
        args[spec.seed_arg] = seed
        args["save_path"] = str(path)
        fn(**_accepted_kwargs(fn, args))
        if not path.exists():
            raise RuntimeError(f"{spec.compute} did not write {path}")
        return str(path)

    fn = _callable(spec.compute)
    args = dict(settings)
    args[spec.seed_arg] = seed
    data = fn(**_accepted_kwargs(fn, args))
    if not isinstance(data, dict):
        raise TypeError(f"{spec.compute} must return a dict, got {type(data)!r}")
    tmp = path.with_name(path.name + f".tmp.{os.getpid()}")
    with tmp.open("wb") as fh:
        np.savez_compressed(fh, **_flatten(data))
    os.replace(tmp, path)
    return str(path)


_FLAT_SEP = "::"


def _flatten(data: Mapping[str, Any], prefix: str = "") -> dict[str, np.ndarray]:
    """Flatten nested result dicts into NPZ-safe numeric arrays.

    The separator is unusual so that numeric/tuple dict keys (rendered as
    strings by NPZ) never split into spurious nesting levels.
    """
    flat: dict[str, np.ndarray] = {}
    for name, value in data.items():
        key = f"{prefix}{name}"
        if isinstance(value, dict):
            flat.update(_flatten(value, key + _FLAT_SEP))
        elif (isinstance(value, (tuple, list)) and value
              and all(isinstance(item, (dict, tuple, list, np.ndarray))
                      for item in value)):
            flat.update(_flatten({str(i): item for i, item in enumerate(value)},
                                 key + _FLAT_SEP))
        else:
            flat[key] = np.asarray(value)
    return flat


def _unflatten(flat: Mapping[str, np.ndarray]) -> dict[str, Any]:
    """Rebuild nested dicts from flattened NPZ keys."""
    root: dict[str, Any] = {}
    for key, value in flat.items():
        node = root
        parts = key.split(_FLAT_SEP)
        for part in parts[:-1]:
            node = node.setdefault(part, {})
        node[parts[-1]] = value
    return root


def _aggregate(chunks: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """Average numeric arrays in fixed seed order; keep metadata verbatim."""
    if not chunks:
        return {}
    result: dict[str, Any] = {}
    for name in chunks[0]:
        values = [chunk[name] for chunk in chunks]
        first = values[0]
        if isinstance(first, dict) and all(isinstance(v, dict) for v in values):
            result[name] = _aggregate(values)  # type: ignore[arg-type]
        elif all(np.isscalar(v) or isinstance(v, np.ndarray) for v in values):
            stacked = np.stack([np.asarray(v, dtype=np.float64) for v in values])
            mean = stacked.mean(axis=0)
            result[name] = mean.item() if mean.ndim == 0 else mean
        else:
            result[name] = first
    return result


def _load_chunk(path: str) -> dict[str, Any]:
    with np.load(path, allow_pickle=False) as data:
        flat = {k: data[k] for k in data.files}
    return _unflatten(flat)


def _staged_path(spec: FigureSpec, filename: str, key: str) -> Path:
    return spec.cache_dir() / "staged" / key / filename


def _committed_path(spec: FigureSpec, filename: str) -> Path:
    return spec.figures_dir() / filename


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


class _ManifestLock:
    """Cross-process file lock (works on Windows, unlike fcntl)."""

    def __enter__(self) -> "_ManifestLock":
        LOCK_PATH.parent.mkdir(parents=True, exist_ok=True)
        deadline = time.time() + 60.0
        while True:
            try:
                self._fh = LOCK_PATH.open("x")
                return self
            except FileExistsError:
                if time.time() > deadline:
                    raise TimeoutError("timed out waiting for manifest lock")
                time.sleep(0.05)

    def __exit__(self, *_exc) -> None:
        self._fh.close()
        LOCK_PATH.unlink(missing_ok=True)


def load_manifest() -> dict[str, Any]:
    """Load the manifest, returning an empty structure when absent."""
    if not MANIFEST_PATH.exists():
        return {"version": 1, "figures": {}}
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def write_manifest(manifest: dict[str, Any]) -> None:
    """Atomically replace the manifest (call while holding ``_ManifestLock``)."""
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(manifest, indent=2, sort_keys=True) + "\n"
    _atomic_write(MANIFEST_PATH, text.encode("utf-8"))


def record_manifest(
    spec: FigureSpec,
    scale: str,
    key: str,
    status: str,
    png_hashes: Mapping[str, str],
) -> None:
    """Record one scale run in the manifest."""
    with _ManifestLock():
        manifest = load_manifest()
        entry = manifest.setdefault("figures", {}).setdefault(
            spec.id,
            {
                "chapter": spec.chapter,
                "label": spec.label,
                "fidelity": spec.fidelity,
                "source": spec.source,
                "outputs": list(spec.outputs),
                "scales": {},
            },
        )
        entry["fidelity"] = spec.fidelity
        entry["source"] = spec.source
        entry["outputs"] = list(spec.outputs)
        entry["scales"][scale] = {
            "settings": spec.settings_for_seed(scale),
            "seeds": list(spec.seeds_for(scale)),
            "cache_key": key,
            "status": status,
            "png_sha256": dict(png_hashes),
        }
        write_manifest(manifest)


def _plot_outputs(spec: FigureSpec, data: dict[str, Any], paths: Sequence[Path],
                  settings: Mapping[str, Any]) -> None:
    """Render aggregated data into PNGs via the spec's plotter."""
    if spec.plot is None:
        raise ValueError(f"{spec.id} has data mode but no plot callable")
    _callable(spec.plot)(data, [str(p) for p in paths], dict(settings), spec)


def run_figure(spec: FigureSpec, scale: str, jobs: int = DEFAULT_JOBS,
               refresh: bool = False, apply: bool = False,
               stage: bool = False) -> dict[str, Any]:
    """Generate (or resume) one figure at one scale.

    ``book`` runs and runs with ``stage=True`` stage candidates and set status
    ``staged``.  ``--apply`` copies staged PNGs over the committed ones and
    marks the record ``approved``.  Unstaged quick runs write committed PNGs
    directly with status ``verified-quick``.

    Returns:
        Small result dict suitable for logging.
    """
    if apply:
        return apply_figure(spec, scale)

    if spec.mode == "asset":
        # Legacy illustrative PNGs whose original settings/title are no longer
        # reproducible: preserve the committed file, record its checksum.
        key = cache_key(spec, scale)
        hashes = {name: _sha256_file(_committed_path(spec, name))
                  for name in spec.outputs}
        record_manifest(spec, scale, key, "asset-preserved", hashes)
        return {"id": spec.id, "scale": scale, "key": key,
                "status": "asset-preserved", "seeds": [0],
                "outputs": list(spec.outputs)}

    settings = spec.settings_for_seed(scale)
    seeds = spec.seeds_for(scale)
    key = cache_key(spec, scale)
    tasks = [(asdict(spec), scale, seed, key, refresh) for seed in seeds]

    if jobs <= 1 or len(tasks) <= 1:
        chunk_paths = [compute_chunk(task) for task in tasks]
    else:
        chunk_paths = [None] * len(tasks)  # type: ignore[list-item]
        with ProcessPoolExecutor(max_workers=jobs, initializer=_init_worker) as pool:
            futures = {pool.submit(compute_chunk, task): i
                       for i, task in enumerate(tasks)}
            for future in as_completed(futures):
                chunk_paths[futures[future]] = future.result()

    # Keep the spec's fixed seed order regardless of worker completion order.
    ordered = chunk_paths

    # Only an explicit unstaged quick run writes committed PNGs.  Book, smoke
    # and --stage runs write candidates so experiments never clobber images.
    stage = stage or scale != "quick"

    if spec.mode == "image":
        source = Path(ordered[0])
        payload = source.read_bytes()
        hashes: dict[str, str] = {}
        for filename in spec.outputs:
            target = (_staged_path(spec, filename, key) if stage
                      else _committed_path(spec, filename))
            _atomic_write(target, payload)
            hashes[filename] = _sha256_file(target)
    else:
        data = _aggregate([_load_chunk(p) for p in ordered])
        aggregate_path = spec.cache_dir() / key / "aggregate.npz"
        with aggregate_path.open("wb") as fh:
            np.savez_compressed(fh, **_flatten(data))
        targets = [(_staged_path(spec, name, key) if stage
                    else _committed_path(spec, name)) for name in spec.outputs]
        for target in targets:
            target.parent.mkdir(parents=True, exist_ok=True)
        plot_settings = dict(settings)
        plot_settings["_scale"] = scale
        _plot_outputs(spec, data, targets, plot_settings)
        hashes = {name: _sha256_file(path) for name, path in zip(spec.outputs, targets)}

    status = "staged" if stage else "verified-quick"
    record_manifest(spec, scale, key, status, hashes)
    return {"id": spec.id, "scale": scale, "key": key, "status": status,
            "seeds": list(seeds), "outputs": list(spec.outputs)}


def apply_figure(spec: FigureSpec, scale: str = "book") -> dict[str, Any]:
    """Copy reviewed staged candidates over committed PNGs after sign-off.

    The key comes from the manifest record, not a fresh source hash: the
    reviewed artifacts are the ones the user approved, even if generator code
    changed afterwards.
    """
    manifest = load_manifest()
    entry = manifest.get("figures", {}).get(spec.id, {})
    record = entry.get("scales", {}).get(scale, {})
    if record.get("status") != "staged":
        raise RuntimeError(f"{spec.id} has no staged {scale} candidates to apply")
    key = record.get("cache_key") or cache_key(spec, scale)
    hashes: dict[str, str] = {}
    for filename in spec.outputs:
        staged = _staged_path(spec, filename, key)
        if not staged.exists():
            raise FileNotFoundError(f"staged candidate missing: {staged}")
        target = _committed_path(spec, filename)
        _atomic_write(target, staged.read_bytes())
        hashes[filename] = _sha256_file(target)
    record_manifest(spec, scale, key, "approved", hashes)
    return {"id": spec.id, "scale": scale, "status": "approved", "outputs": list(spec.outputs)}


def audit_manifest(specs: Sequence[FigureSpec] | None = None) -> dict[str, Any]:
    """Check every registered figure and every committed PNG's axis decision."""
    specs = list(specs) if specs else list(REGISTRY.values())
    manifest = load_manifest()
    entries = manifest.get("figures", {})
    issues: list[str] = []
    for spec in specs:
        entry = entries.get(spec.id)
        if entry is None:
            issues.append(f"{spec.id}: no manifest entry")
            continue
        scales = entry.get("scales", {})
        if not any("settings" in rec and "seeds" in rec and "status" in rec
                   for rec in scales.values()):
            issues.append(f"{spec.id}: no settings/seed/status record")

    axis_audit = manifest.get("axis_audit", {})
    pngs = sorted(REPO_ROOT.glob("chapter_*/figures/*.png"))
    for png in pngs:
        rel = str(png.relative_to(REPO_ROOT)).replace("\\", "/")
        record = axis_audit.get(rel)
        if not record:
            issues.append(f"{rel}: no axis audit entry")
            continue
        for field in ("scale", "decision", "source"):
            if not record.get(field):
                issues.append(f"{rel}: axis audit missing {field}")
    return {"ok": not issues, "issues": issues, "figures": len(specs),
            "axis_entries": len(axis_audit), "pngs": len(pngs)}


def _import_all_generators() -> list[FigureSpec]:
    """Import every chapter generator to populate the registry."""
    for path in sorted(REPO_ROOT.glob("chapter_*/figures/generate_figures.py")):
        module_name = f"{path.parent.parent.name}.figures.generate_figures"
        try:
            module = importlib.import_module(module_name)
        except (ImportError, ValueError) as exc:
            print(f"warning: could not import {module_name}: {exc}", file=sys.stderr)
            continue
        for spec in getattr(module, "FIGURES", ()):
            register_spec(spec)
    return list(REGISTRY.values())


def _parse_args(argv: Sequence[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--chapter", type=int, help="chapter number (3..13)")
    parser.add_argument("--scale", choices=SCALES, default="quick")
    parser.add_argument("--only", help="comma-separated figure ids")
    parser.add_argument("--jobs", type=int, default=DEFAULT_JOBS)
    parser.add_argument("--refresh", action="store_true", help="ignore cached chunks")
    parser.add_argument("--stage", action="store_true",
                        help="write candidates to .cache/staged without touching committed PNGs")
    parser.add_argument("--apply", action="store_true", help="approve staged candidates")
    parser.add_argument("--list", action="store_true", help="list registered figures")
    parser.add_argument("--audit", action="store_true", help="audit manifest coverage")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    args = _parse_args(argv)
    if args.list or args.audit:
        specs = _import_all_generators()
        if args.list:
            for spec in sorted(specs, key=lambda s: s.id):
                print(f"{spec.id:<28} {spec.fidelity:<12} {spec.label}")
        if args.audit:
            result = audit_manifest(specs)
            print(f"audit: {'OK' if result['ok'] else 'ISSUES'} "
                  f"({result['figures']} figures)")
            for issue in result["issues"]:
                print("  -", issue)
            return 0 if result["ok"] else 1
        return 0

    if args.chapter is None:
        print("--chapter is required (or use --list / --audit)", file=sys.stderr)
        return 2

    specs = _import_all_generators()
    selected = [s for s in specs if s.chapter == args.chapter]
    if args.only:
        wanted = {part.strip() for part in args.only.split(",") if part.strip()}
        selected = [s for s in selected if s.id in wanted]
    if not selected:
        print(f"no figures registered for chapter {args.chapter}", file=sys.stderr)
        return 2

    for spec in sorted(selected, key=lambda s: s.id):
        result = (apply_figure(spec, args.scale) if args.apply
                  else run_figure(spec, args.scale, jobs=args.jobs,
                                  refresh=args.refresh, stage=args.stage))
        print(f"[{result['status']}] {result['id']} "
              f"(scale={result['scale']}, key={result.get('key', '-')})", flush=True)
    return 0


def run_chapter(chapter: int, specs: Sequence[FigureSpec], *,
                scale: str = "quick", argv: Sequence[str] | None = None) -> int:
    """Entry point used by generator scripts.

    The generator's registered specs are used when present; command-line
    options still work (``--scale book`` etc.).  Plain invocation defaults to
    ``quick`` so tool calls stay fast.
    """
    for spec in specs:
        register_spec(spec)
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        args = ["--scale", scale]
    elif "--scale" not in args:
        args = ["--scale", scale] + args
    namespace = _parse_args(args)
    if namespace.chapter is None:
        namespace.chapter = chapter
    if namespace.chapter != chapter:
        raise ValueError(f"chapter mismatch: {namespace.chapter} != {chapter}")

    selected = list(specs)
    if namespace.only:
        wanted = {part.strip() for part in namespace.only.split(",") if part.strip()}
        selected = [s for s in selected if s.id in wanted]
    for spec in sorted(selected, key=lambda s: s.id):
        result = (apply_figure(spec, namespace.scale) if namespace.apply
                  else run_figure(spec, namespace.scale, jobs=namespace.jobs,
                                  refresh=namespace.refresh,
                                  stage=namespace.stage))
        print(f"[{result['status']}] {result['id']} "
              f"(scale={namespace.scale}, key={result.get('key', '-')})", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


__all__ = [
    "DEFAULT_JOBS", "REGISTRY", "FigureSpec", "SCALES", "apply_figure",
    "audit_manifest", "cache_key", "load_manifest", "main", "register_spec",
    "run_chapter", "run_figure",
]
