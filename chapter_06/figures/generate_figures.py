"""Regenerate all Chapter 6 figures.

Run from the repository root::

    python chapter_06/figures/generate_figures.py              # quick scale
    python chapter_06/figures/generate_figures.py --scale book # opt-in

The two figures whose run counts are printed in the book (Example 6.2: 100
repetitions; Fig. 6.7: 10,000 runs) are generated in data mode: an experiment
function returns arrays, the cache stores per-seed chunks, and a thin plotter
renders them. Fig. 6.6 stays illustrative because the book's "50,000/10"
setting is ambiguous.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from scripts.figure_scale import FigureSpec, run_chapter  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def plot_example_6_2_from_data(data, paths, settings, spec) -> None:
    """Render Example 6.2 curves from cached data."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    alpha = settings.get("alpha", 0.1)
    x = np.arange(1, len(data["td0"]) + 1)
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.plot(x, data["td0"], label=f"TD(0), alpha={alpha}")
    ax.plot(x, data["mc"], label=f"MC, alpha={alpha}")
    ax.set_xlabel("Episodes")
    ax.set_ylabel("RMS error (averaged over states)")
    if settings.get("_scale") == "book":
        title = "S&B (2nd ed.), Sec. 6.2, Example 6.2: Random walk TD vs MC"
    else:
        title = ("S&B (2nd ed.), Sec. 6.2, Example 6.2: Random walk TD vs MC\n"
                 "(unnumbered result panel; 2nd-ed. Figure 6.2 is batch updating)")
    ax.set_title(title)
    ax.legend()
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def _smooth(y, width):
    """Moving average used by the Figure 6.7 plotter."""
    if width <= 1:
        return y
    return np.convolve(y, np.ones(width) / width, mode="valid")


def plot_figure_6_7_from_data(data, paths, settings, spec) -> None:
    """Render the Figure 6.7 comparison from cached data."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    width = int(settings.get("smooth_window", 10))
    episodes = np.asarray(data["episodes"])
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.plot(episodes, data["q_learning_left"], alpha=0.3, lw=0.8,
            color="tab:orange", label="Q-learning (raw)")
    ax.plot(episodes, data["double_q_learning_left"], alpha=0.3, lw=0.8,
            color="tab:green", label="Double Q-learning (raw)")
    ax.plot(episodes[width - 1:], _smooth(data["q_learning_left"], width),
            color="tab:orange", label="Q-learning")
    ax.plot(episodes[width - 1:], _smooth(data["double_q_learning_left"], width),
            color="tab:green", label="Double Q-learning")
    ax.set_xlabel("Episodes")
    ax.set_ylabel("% left")
    ax.set_ylim(bottom=0)
    suffix = "" if settings.get("_scale") == "book" else " (reduced runs; illustrative)"
    ax.set_title("S&B (2nd ed.), Sec. 6.7, Example 6.7 / Fig. 6.7:\n"
                 "Comparison of Q-learning and Double Q-learning" + suffix)
    ax.legend()
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


FIGURES = [
    FigureSpec(
        id="ch06.example_6_2",
        chapter=6,
        compute="chapter_06.solution.run_random_walk_comparison",
        plot="chapter_06.figures.generate_figures.plot_example_6_2_from_data",
        presets={"smoke": {"repeats": 5, "episodes": 20, "alpha": 0.1},
                 "quick": {"repeats": 30, "episodes": 100, "alpha": 0.1},
                 "book": {"repeats": 100, "episodes": 100, "alpha": 0.1}},
        outputs=("example_6_2_random_walk_td_mc.png",),
        fidelity="book",
        source="Example 6.2: book averages over 100 repetitions (chapter README).",
        label="Example 6.2 random walk TD vs MC",
    ),
    FigureSpec(
        id="ch06.fig_6_2_batch",
        chapter=6,
        compute="chapter_06.solution.plot_figure_6_2_batch_updating",
        presets={"smoke": {"repeats": 4, "n_walks": 8},
                 "quick": {"repeats": 30, "n_walks": 50},
                 "book": {"repeats": 100, "n_walks": 100}},
        outputs=("fig_6_2_batch_updating.png",),
        mode="image",
        source="Fig. 6.2: book averages over 100 repetitions (chapter README).",
        label="Fig. 6.2 batch updating",
    ),
    FigureSpec(
        id="ch06.fig_6_3_windy",
        chapter=6,
        compute="chapter_06.solution.plot_figure_6_3_windy_gridworld",
        presets={"smoke": {"n_episodes": 200}, "quick": {"n_episodes": 2000},
                 "book": {"n_episodes": 2000}},
        outputs=("fig_6_3_windy_sarsa.png",),
        mode="image",
        label="Fig. 6.3 windy gridworld Sarsa",
    ),
    FigureSpec(
        id="ch06.fig_6_4_cliff",
        chapter=6,
        compute="chapter_06.solution.plot_figure_6_4_cliff_walking",
        presets={"smoke": {"n_episodes": 60}, "quick": {"n_episodes": 300},
                 "book": {"n_episodes": 300}},
        outputs=("fig_6_4_cliff_walking.png",),
        mode="image",
        label="Fig. 6.4 cliff walking",
    ),
    FigureSpec(
        id="ch06.fig_6_6_td_control",
        chapter=6,
        compute="chapter_06.solution.plot_figure_6_6_td_control_performance",
        presets={"smoke": {"n_episodes": 100, "repeats": 2},
                 "quick": {"n_episodes": 1000, "repeats": 3},
                 "book": {"n_episodes": 1000, "repeats": 3}},
        outputs=("fig_6_6_td_control_performance.png",),
        mode="image",
        source="Book prints '50,000/10' ambiguously; left illustrative (no guess).",
        label="Fig. 6.6 TD control performance (ambiguous settings)",
    ),
    FigureSpec(
        id="ch06.fig_6_7_double_q",
        chapter=6,
        compute="chapter_06.solution.maximization_bias_experiment",
        plot="chapter_06.figures.generate_figures.plot_figure_6_7_from_data",
        presets={"smoke": {"n_episodes": 50, "repeats": 8, "smooth_window": 10},
                 "quick": {"n_episodes": 200, "repeats": 100, "smooth_window": 10},
                 "book": {"n_episodes": 200, "repeats": 1250, "smooth_window": 10,
                          "seeds": (0, 1, 2, 3, 4, 5, 6, 7)}},
        outputs=("fig_6_7_double_q_learning.png",),
        fidelity="book",
        source="Fig. 6.7: book averaged over 10,000 runs (8 seeds x 1250).",
        label="Fig. 6.7 double Q-learning",
    ),
    FigureSpec(
        id="ch06.fig_6_9_king_moves",
        chapter=6,
        compute="chapter_06.solution.plot_figure_6_9_king_moves",
        presets={"smoke": {"n_episodes": 100}, "quick": {"n_episodes": 1000},
                 "book": {"n_episodes": 1000}},
        outputs=("fig_6_9_king_moves.png",),
        mode="image",
        label="Exercise 6.9 king moves",
    ),
    FigureSpec(
        id="ch06.fig_6_10_stochastic_wind",
        chapter=6,
        compute="chapter_06.solution.plot_figure_6_10_stochastic_wind",
        presets={"smoke": {"n_episodes": 100}, "quick": {"n_episodes": 1500},
                 "book": {"n_episodes": 1500}},
        outputs=("fig_6_10_stochastic_wind.png",),
        mode="image",
        label="Exercise 6.10 stochastic wind",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(6, FIGURES)


if __name__ == "__main__":
    main()
