"""Regenerate Chapter 11 figures (book Chapter 11, Off-policy Approximation).

Run from the repository root::

    python chapter_11/figures/generate_figures.py              # quick scale
    python chapter_11/figures/generate_figures.py --scale book # opt-in

Baird-counterexample panels use expected (full-distribution) rather than
sampled updates, so they remain labelled illustrative at every scale.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from scripts.figure_scale import FigureSpec, run_chapter  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def plot_11_2(data, paths, settings, spec) -> None:
    """Render the two Fig. 11.2 instability panels from cached trajectories."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    for ax, mode, label in (
        (axes[0], "semi_gradient_td", "semi-gradient off-policy TD"),
        (axes[1], "semi_gradient_dp", "semi-gradient DP (expected)"),
    ):
        ax.plot(np.linalg.norm(data[mode], axis=1))
        ax.set_yscale("log")
        ax.set_xlabel("Updates")
        ax.set_ylabel("$\\|w\\|$")
        ax.set_title(label)
    fig.suptitle("S&B (2nd ed.), Fig. 11.2: instability on Baird's counterexample\n"
                 "illustrative expected-update reproduction (book uses sampled updates)",
                 fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.90))
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def _component_plot(data, paths, settings, spec) -> None:
    """Render weight components + norm for a cached Baird trajectory."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    traj = np.asarray(data["traj"])
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    for i in range(traj.shape[1]):
        axes[0].plot(traj[:, i], label=f"$w_{i + 1}$")
    axes[0].set_xlabel("Updates")
    axes[0].set_ylabel("Weight component")
    axes[0].legend(fontsize=7)
    axes[1].plot(np.linalg.norm(traj, axis=1))
    axes[1].set_yscale("log")
    axes[1].set_xlabel("Updates")
    axes[1].set_ylabel("$\\|w\\|$")
    axes[1].set_title("Norm")
    fig.suptitle("S&B (2nd ed.), " + spec.label + "\n"
                 "illustrative expected-update reproduction on Baird's star",
                 fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.90))
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


FIGURES = [
    FigureSpec(
        id="ch11.fig_11_2", chapter=11,
        compute="chapter_11.figure_experiments.figure_11_2_data",
        plot="chapter_11.figures.generate_figures.plot_11_2",
        presets={"smoke": {"n_steps": 40, "alpha": 0.01},
                 "quick": {"n_steps": 300, "alpha": 0.01},
                 "book": {"n_steps": 300, "alpha": 0.01}},
        outputs=("fig_11_2_baird_divergence.png",),
        source="Book uses sampled updates; expected updates are illustrative.",
        label="Fig. 11.2 Baird divergence",
    ),
    FigureSpec(
        id="ch11.fig_11_6", chapter=11,
        compute="chapter_11.figure_experiments.figure_11_6_data",
        plot="chapter_11.figures.generate_figures._component_plot",
        presets={"smoke": {"n_steps": 40, "alpha": 0.01},
                 "quick": {"n_steps": 300, "alpha": 0.01},
                 "book": {"n_steps": 300, "alpha": 0.01}},
        outputs=("fig_11_6_tdc_baird.png",),
        source="Expected-update TDC reproduction; illustrative.",
        label="Fig. 11.6: TDC on Baird's counterexample",
    ),
    FigureSpec(
        id="ch11.fig_11_7", chapter=11,
        compute="chapter_11.figure_experiments.figure_11_7_data",
        plot="chapter_11.figures.generate_figures._component_plot",
        presets={"smoke": {"n_steps": 40, "alpha": 0.01},
                 "quick": {"n_steps": 300, "alpha": 0.01},
                 "book": {"n_steps": 300, "alpha": 0.01}},
        outputs=("fig_11_7_emphatic_td_baird.png",),
        source="Expected-update emphatic TD reproduction; illustrative.",
        label="Fig. 11.7: one-step emphatic TD",
    ),
    FigureSpec(
        id="ch11.example_11_1_divergence", chapter=11,
        compute="chapter_11.solution.plot_figure_11_divergence",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("example_11_1_divergence.png",), mode="image",
        label="Example 11.1 divergence",
    ),
    FigureSpec(
        id="ch11.example_11_2_mspbe", chapter=11,
        compute="chapter_11.solution.plot_figure_11_mspbe",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("example_11_2_mspbe.png",), mode="image",
        label="Example 11.2 MSPBE",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(11, FIGURES)


if __name__ == "__main__":
    main()
