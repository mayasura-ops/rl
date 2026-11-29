"""Tests for the tracked figure inventory and the newly audited figures."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from chapter_02.solution import run_parameter_study  # noqa: E402
from chapter_04.solution import small_gridworld_values  # noqa: E402
from chapter_09 import figure_experiments as fe  # noqa: E402
from scripts import figure_scale as fs  # noqa: E402


def _inventory() -> dict:
    path = ROOT / "config" / "figure_inventory.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_inventory_covers_every_numbered_figure_once():
    """The tracked inventory has one unique entry per local PDF figure label."""
    inventory = _inventory()
    figures = inventory["figures"]
    assert inventory["figure_count"] == 104
    assert len(figures) == 104
    labels = [entry["label"] for entry in figures]
    assert len(labels) == len(set(labels))
    assert {entry["chapter"] for entry in figures} == set(range(1, 18))
    for entry in figures:
        assert entry["status"] in {
            "already_implemented", "implemented_missing", "descoped"
        }
        assert entry["caption"]
        if entry["status"] == "descoped":
            assert entry["reason"]
        else:
            assert entry["output"]


def test_inventory_existing_outputs_exist():
    """Every already-implemented inventory entry points at a committed PNG."""
    for entry in _inventory()["figures"]:
        if entry["status"] == "already_implemented":
            assert (ROOT / entry["output"]).exists(), entry["label"]


def test_audited_new_figures_are_registered():
    """The seven figures classified as missing are now runner specs."""
    specs = fs._import_all_generators()
    ids = {spec.id for spec in specs}
    missing = {
        entry["implementation_id"]
        for entry in _inventory()["figures"]
        if entry["status"] == "implemented_missing"
    }
    assert missing == {
        "ch02.fig_2_6_parameter_study",
        "ch04.fig_4_1_policy_evaluation",
        "ch09.fig_9_3",
        "ch09.fig_9_4",
        "ch09.fig_9_8",
        "ch09.fig_9_11",
        "ch09.fig_9_13",
    }
    assert missing <= ids


def test_ch02_parameter_study_smoke():
    """Fig. 2.6 returns one finite point per parameter setting."""
    results = run_parameter_study(steps=10, runs=2, seed=0)
    assert set(results) == {
        "epsilon-greedy", "UCB", "gradient bandit", "greedy, optimistic init"
    }
    for data in results.values():
        assert data["parameters"].shape == data["average_reward"].shape
        assert np.all(np.isfinite(data["average_reward"]))
        assert np.all(np.diff(data["parameters"]) > 0)


def test_ch04_gridworld_matches_book_values():
    """Fig. 4.1's k=1 and converged grids match the printed values."""
    values = small_gridworld_values()
    assert values[1].reshape(4, 4)[0, 1] == -1.0
    converged = values[None].reshape(4, 4)
    assert converged[0, 0] == 0.0
    assert converged[3, 3] == 0.0
    assert np.allclose(converged[0, 1:], [-14.0, -20.0, -22.0])
    assert np.allclose(converged[1:, 0], [-14.0, -20.0, -22.0])


def test_ch09_basis_function_shapes_and_values():
    """Figs. 9.3/9.4/9.13 follow the printed Fourier/RBF formulas."""
    d3 = fe.figure_9_3_data(n_points=11)
    assert d3["curves"].shape == (4, 11)
    assert np.allclose(d3["curves"][0], np.cos(np.pi * d3["x"]))
    assert np.allclose(d3["curves"][1], np.cos(2.0 * np.pi * d3["x"]))

    d4 = fe.figure_9_4_data(n_points=7)
    assert d4["features"].shape == (6, 7, 7)
    assert d4["pairs"].shape == (6, 2)

    d13 = fe.figure_9_13_data(n_points=101, n_centers=5, width=0.1)
    assert d13["curves"].shape == (5, 101)
    assert np.all(d13["curves"].max(axis=1) > 0.99)


def test_ch09_feature_width_smoke():
    """Fig. 9.8 returns finite snapshots with the requested shape."""
    data = fe.figure_9_8_data(
        n_features=10, examples=(5, 10), n_eval=20, seed=0
    )
    assert data["snapshots"].shape == (3, 2, 20)
    assert np.all(np.isfinite(data["snapshots"]))
    assert data["target"].shape == (20,)


def test_ch09_tile_offset_patterns_are_normalised():
    """Fig. 9.11's generalization strengths are shared-tile fractions."""
    data = fe.figure_9_11_data(
        n_tilings=2, tiles_per_tiling=2, n_points=21
    )
    patterns = data["patterns"]
    assert patterns.shape == (2, 8, 21, 21)
    assert np.all(patterns >= 0.0)
    assert np.all(patterns <= 1.0)
    assert patterns.max() == 1.0
    assert patterns.min() == 0.0
