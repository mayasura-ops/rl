"""Regenerate all Chapter 7 figures.

Run from the repository root::

    python chapter_07/figures/generate_figures.py              # quick scale
    python chapter_07/figures/generate_figures.py --scale book # opt-in

Figure 7.2's experiment function returns arrays; the plotter in this module is
thin. The book prints 100 repetitions (the alpha grid is a repository choice).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from scripts.figure_scale import FigureSpec, run_chapter  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

NS = (1, 2, 4, 8, 16, 32, 64, 128, 256, 512)
ALPHAS = tuple(np.arange(0.0, 1.01, 0.1))


def plot_figure_7_2_from_data(data, paths, settings, spec) -> None:
    """Render Figure 7.2 from cached, seed-averaged data."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    for n in data["ns"]:
        ax.plot(data["alphas"], data["curves"][str(int(n))], marker="o", markersize=4,
                label=str(int(n)))
    ax.set_xlabel("alpha")
    ax.set_ylabel("RMS error (avg over states, first 10 episodes)")
    ax.set_title("S&B (2nd ed.), Sec. 7.1, Example 7.1 / Fig. 7.2:\n"
                 "n-step TD prediction on a 19-state random walk")
    ax.legend(title="n")
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


FIGURES = [
    FigureSpec(
        id="ch07.fig_7_2",
        chapter=7,
        compute="chapter_07.solution.run_n_step_prediction_experiment",
        plot="chapter_07.figures.generate_figures.plot_figure_7_2_from_data",
        presets={"smoke": {"repeats": 2, "n_episodes": 3, "ns": (1, 2, 4),
                           "alphas": (0.0, 0.5, 1.0)},
                 "quick": {"repeats": 100, "n_episodes": 10, "ns": NS,
                           "alphas": ALPHAS},
                 "book": {"repeats": 25, "n_episodes": 10, "ns": NS,
                          "alphas": ALPHAS, "seeds": (0, 1, 2, 3)}},
        outputs=("fig_7_2_n_step_td_alpha.png",),
        fidelity="book",
        source="Fig. 7.2: 100 repetitions printed; alpha grid is a repo choice.",
        label="Fig. 7.2 n-step TD prediction",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(7, FIGURES)


if __name__ == "__main__":
    main()
