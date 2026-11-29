"""Tests for the shared figure-scale runner and the vectorised experiments."""

from __future__ import annotations

import os
import pickle
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import figure_scale as fs  # noqa: E402


@pytest.fixture(scope="module")
def specs():
    """All registered figure specs."""
    return fs._import_all_generators()


def test_presets_resolve_for_every_figure(specs):
    """Every figure defines all three scales and resolves cleanly."""
    assert specs, "no figure specs registered"
    assert {s.id for s in specs} >= {"ch06.fig_6_7_double_q", "ch12.random_walk"}
    for spec in specs:
        assert set(fs.SCALES) <= set(spec.presets), spec.id
        for scale in fs.SCALES:
            settings = spec.resolved(scale)
            assert isinstance(settings, dict)
        assert spec.mode in ("array", "image", "asset"), spec.id
    with pytest.raises(ValueError):
        specs[0].resolved("not-a-scale")


def test_book_seeds_are_declared(specs):
    """Book-scale specs with multiple seeds declare them in the preset.

    A figure may legitimately average over far more runs than there are
    workers (e.g. the book's 100-run Mountain Car curves); workers are reused
    in batches, so no upper bound tied to DEFAULT_JOBS applies.
    """
    multi = [s for s in specs if len(s.seeds_for("book")) > 1]
    assert multi, "expected at least one parallel book job"
    for spec in multi:
        seeds = spec.seeds_for("book")
        assert len(seeds) == len(set(seeds)), spec.id
        assert "_seeds" in spec.resolved("book")


def test_axis_audit_covers_every_committed_png(specs):
    """Every committed PNG has a recorded scale decision."""
    result = fs.audit_manifest(specs)
    assert result["ok"], result["issues"]
    assert result["axis_entries"] == result["pngs"]


def test_cache_key_stable_and_sensitive(specs):
    """Cache keys are deterministic and change with settings/sources."""
    spec = specs[0]
    assert fs.cache_key(spec, "quick") == fs.cache_key(spec, "quick")
    changed = replace(spec, presets={**spec.presets, "quick": {"seed": 999}})
    assert fs.cache_key(changed, "quick") != fs.cache_key(spec, "quick")
    changed_source = replace(spec, source_files=("README.md",))
    assert fs.cache_key(changed_source, "quick") != fs.cache_key(spec, "quick")


def test_jobs_are_picklable_and_top_level(specs):
    """Spawn workers must be able to unpickle every compute/plot callable."""
    for spec in specs:
        fn = fs._callable(spec.compute)
        assert callable(fn), spec.compute
        pickle.dumps(fn)
        if spec.plot:
            pickle.dumps(fs._callable(spec.plot))
        pickle.dumps((fs.asdict(spec), "book", 0, "key", False))


def test_aggregate_uses_fixed_seed_order():
    """Numeric arrays are averaged; metadata from the first seed survives."""
    chunks = [
        {"a": np.array([1.0, 2.0]), "nested": {"b": np.array([3.0])}, "meta": np.array(7)},
        {"a": np.array([3.0, 4.0]), "nested": {"b": np.array([5.0])}, "meta": np.array(7)},
    ]
    out = fs._aggregate(chunks)
    assert np.allclose(out["a"], [2.0, 3.0])
    assert np.allclose(out["nested"]["b"], [4.0])
    assert out["meta"] == 7


def test_flatten_unflatten_roundtrip():
    """Nested data with numeric/tuple keys survives NPZ caching."""
    data = {"curves": {(1, 2): np.arange(3.0), "alpha": np.array(0.1)}, "n": np.int64(5)}
    flat = fs._flatten(data)
    assert all(isinstance(v, np.ndarray) for v in flat.values())
    restored = fs._unflatten(flat)
    assert np.allclose(restored["curves"]["(1, 2)"], [0.0, 1.0, 2.0])
    assert np.allclose(restored["curves"]["alpha"], 0.1)
    assert int(restored["n"]) == 5


def test_resume_reuses_chunks_and_refresh_recomputes(monkeypatch, tmp_path):
    """A second run hits the cache; --refresh rewrites the chunk."""
    monkeypatch.setattr(fs, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(fs, "MANIFEST_PATH", tmp_path / "manifest.json")
    monkeypatch.setattr(fs, "LOCK_PATH", tmp_path / "manifest.lock")
    spec = fs.FigureSpec(
        id="test.resume", chapter=99,
        compute="chapter_03.solution.plot_recycling_robot_example",
        presets={scale: {} for scale in fs.SCALES},
        outputs=("x.png",), mode="image",
    )
    first = fs.run_figure(spec, "quick", jobs=1)
    chunk = Path(fs._chunk_path(spec, "quick", first["key"], 0))
    assert chunk.exists()
    original_mtime = chunk.stat().st_mtime_ns

    fs.run_figure(spec, "quick", jobs=1)
    assert chunk.stat().st_mtime_ns == original_mtime, "cache was not reused"

    os.utime(chunk, ns=(1_000_000_000, 1_000_000_000))
    fs.run_figure(spec, "quick", jobs=1, refresh=True)
    assert chunk.stat().st_mtime_ns > 1_000_000_000, "--refresh did not recompute"


def test_manifest_audit_covers_committed_pngs(specs):
    """Every committed figure PNG is registered and has a manifest record."""
    result = fs.audit_manifest(specs)
    assert result["ok"], result["issues"]


def test_uniform_stream_matches_sequential_rng():
    """Blocked draws must reproduce the original per-step RNG sequence."""
    from chapter_09.figure_experiments import _UniformStream

    rng_block = np.random.default_rng(1234)
    rng_one = np.random.default_rng(1234)
    stream = _UniformStream(rng_block, block=16)
    for _ in range(100):
        assert stream.next() == float(rng_one.random())


def test_cost_to_go_grid_matches_reference():
    """Vectorised grid equals the per-point tile-coded reference."""
    from chapter_09.solution import TileCoder
    from chapter_10.figure_experiments import cost_to_go_grid
    from chapter_10.solution import mountain_car_features

    rng = np.random.default_rng(0)
    weights = rng.normal(size=(3, 8 * 8 * 8))
    positions, velocities, grid = cost_to_go_grid(weights, n_pos=3, n_vel=4)
    coder = TileCoder((-1.2, 0.5), (-0.07, 0.07), tiles_per_tiling=8, n_tilings=8)
    reference = np.zeros((3, 4))
    for i, p in enumerate(positions):
        for j, v in enumerate(velocities):
            x = mountain_car_features(float(p), float(v))
            reference[i, j] = -float(np.max(weights @ x))
    assert np.allclose(grid, reference)
    assert coder.n_features == weights.shape[1]


def test_ch12_vectorised_sweeps_match_reference():
    """The array-based TD(lambda) sweeps preserve the original arithmetic."""
    from chapter_12.figure_experiments import (
        _offline_lambda_sweep,
        _td_lambda_sweep,
        _true_online_sweep,
    )

    states = tuple(range(5))
    true = {s: s / 4 for s in states}
    seq = [0, 1, 2, 3, 4, 3, 2]
    rewards = [-1.0, 0.0, 0.0, 0.0, 1.0, 0.0]

    def naive_td(values, traces, lam, alpha, gamma):
        for t in range(len(rewards)):
            s = seq[t]
            boot = values.get(seq[t + 1], 0.0)
            delta = rewards[t] + gamma * boot - values[s]
            traces[s] += 1.0
            for st in states:
                values[st] += alpha * delta * traces[st]
                traces[st] *= gamma * lam

    def naive_true(values, traces, lam, alpha, gamma):
        for t in range(len(rewards)):
            s = seq[t]
            v_old = values[s]
            v_next = values.get(seq[t + 1], 0.0)
            delta = rewards[t] + gamma * v_next - v_old
            old_z = traces[s]
            for st in states:
                traces[st] *= gamma * lam
            traces[s] += 1.0 - alpha * gamma * lam * old_z
            for st in states:
                values[st] += alpha * (delta + v_old - values[st]) * traces[st]
            values[s] -= alpha * (v_old - values[s])

    for lam, alpha in ((0.0, 0.1), (0.8, 0.3), (1.0, 0.5)):
        v_ref, z_ref = dict.fromkeys(states, 0.1), dict.fromkeys(states, 0.0)
        naive_td(v_ref, z_ref, lam, alpha, 1.0)
        v, z = dict.fromkeys(states, 0.1), dict.fromkeys(states, 0.0)
        _td_lambda_sweep(v, z, states, seq, rewards, lam, alpha, 1.0, true)
        assert np.allclose([v[s] for s in states], [v_ref[s] for s in states])
        assert np.allclose([z[s] for s in states], [z_ref[s] for s in states])

        v_ref, z_ref = dict.fromkeys(states, 0.1), dict.fromkeys(states, 0.0)
        naive_true(v_ref, z_ref, lam, alpha, 1.0)
        v, z = dict.fromkeys(states, 0.1), dict.fromkeys(states, 0.0)
        _true_online_sweep(v, z, states, seq, rewards, lam, alpha, 1.0, true)
        assert np.allclose([v[s] for s in states], [v_ref[s] for s in states])

    values = dict.fromkeys(states, 0.2)
    v_ref = dict(values)
    g = 0.0
    targets = [0.0] * len(rewards)
    for t in range(len(rewards) - 1, -1, -1):
        boot = v_ref.get(seq[t + 1], 0.0)
        g = rewards[t] + ((1.0 - 0.9) * boot + 0.9 * g)
        targets[t] = g
    for t in range(len(rewards)):
        v_ref[seq[t]] += 0.2 * (targets[t] - values[seq[t]])
    _offline_lambda_sweep(values, states, seq, rewards, 0.9, 0.2, 1.0, true)
    assert np.allclose([values[s] for s in states], [v_ref[s] for s in states])
