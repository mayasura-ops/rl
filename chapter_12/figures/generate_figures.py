"""Regenerate all Chapter 12 (book Ch. 12, Eligibility Traces) figures.

Run from the repository root::

    python chapter_12/figures/generate_figures.py              # quick scale
    python chapter_12/figures/generate_figures.py --scale book # opt-in

The random-walk panels use the book's 100 repetitions at book scale. The
Mountain Car panels and the Cart/Pole + Puddle World panels of Fig. 12.14 stay
illustrative; the latter two are intentionally empty (no fabricated data).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from chapter_12.figure_experiments import (  # noqa: E402
    LAMBDAS,
    mountain_car_lambda_curves,
    random_walk_lambda_curves,
)
from scripts.figure_scale import FigureSpec, run_chapter  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def plot_walk_figures(data, paths, settings, spec) -> None:
    """Render Figs. 12.3, 12.6 and 12.8 from cached walk data."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    alphas = np.asarray(data["alphas"])
    for path, fig_no, name, label in zip(
        paths,
        ("12.3", "12.6", "12.8"),
        ("offline", "td", "true_online"),
        ("off-line $\\lambda$-return algorithm", "TD($\\lambda$)",
         "on-line $\\lambda$-return / true online TD($\\lambda$)"),
    ):
        fig, ax = plt.subplots(figsize=(8, 5))
        for lam in LAMBDAS:
            err = np.clip(np.asarray(data["curves"][name][str(lam)]), 0, 1.2)
            ax.plot(alphas, err, "o-", markersize=3, label=f"$\\lambda={lam:g}$")
        ax.set_xlabel("$\\alpha$")
        ax.set_ylabel("RMS error at the end of the episode")
        ax.set_ylim(0, 1.2)
        ax.legend(fontsize=8, ncol=2)
        suffix = "" if settings.get("_scale") == "book" else "\n(illustrative, reduced scale)"
        ax.set_title(f"S&B (2nd ed.), Fig. {fig_no}: 19-state random walk, "
                     f"{label}{suffix}")
        fig.tight_layout()
        fig.savefig(path, dpi=150, bbox_inches="tight")
        plt.close(fig)


def plot_mountain_car_figures(data, paths, settings, spec) -> None:
    """Render Figs. 12.10 and 12.11 from cached Mountain Car data."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    episodes = np.arange(1, len(next(iter(data.values()))) + 1)
    fig, ax = plt.subplots(figsize=(8, 5))
    for name, steps in data.items():
        raw = np.asarray(steps)
        smooth = np.convolve(raw, np.ones(10) / 10, mode="valid")
        ax.plot(episodes, raw, color="0.85", linewidth=0.6)
        ax.plot(episodes[9:], smooth, label=name, linewidth=1.5)
    ax.set_xlabel("Episode")
    ax.set_ylabel("Steps per episode")
    ax.legend(fontsize=8)
    ax.set_title("S&B (2nd ed.), Fig. 12.10: Sarsa($\\lambda$) with replacing traces\n"
                 "on Mountain Car (illustrative, tile-coded linear agent)")
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    labels = list(data)
    final = [float(np.mean(list(data[k])[-20:])) for k in labels]
    ax.bar(labels, final, color=["0.7", "0.5", "tab:blue", "tab:green"])
    ax.set_ylabel("Steps per episode (last 20)")
    ax.set_title("S&B (2nd ed.), Fig. 12.11: comparison of Sarsa($\\lambda$) variants\n"
                 "(illustrative; book includes True Online Sarsa($\\lambda$))")
    fig.tight_layout()
    fig.savefig(paths[1], dpi=150, bbox_inches="tight")
    plt.close(fig)


def compute_12_14(save_path=None, seed=0, repeats=5, n_episodes=10,
                  car_episodes=200, **_settings):
    """Illustrative partial Fig. 12.14 (two data panels; two empty panels)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    walk = random_walk_lambda_curves(repeats=repeats, n_episodes=n_episodes, seed=seed)
    car = mountain_car_lambda_curves(episodes=car_episodes, seed=seed)
    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    best = []
    for lam in LAMBDAS:
        err = np.asarray(walk["curves"]["td"][lam])
        best.append(np.nanmin(np.clip(err, 0, 1.2)))
    axes[0, 0].plot(LAMBDAS, best, "o-")
    axes[0, 0].set_title("19-state random walk: best TD($\\lambda$)")
    axes[0, 0].set_xlabel("$\\lambda$")
    axes[0, 0].set_ylabel("lowest RMS error")
    for name, steps in car.items():
        axes[0, 1].plot(np.arange(1, len(steps) + 1), steps, label=name, linewidth=1)
    axes[0, 1].set_title("Mountain Car: steps per episode")
    axes[0, 1].set_xlabel("Episode")
    axes[0, 1].legend(fontsize=7)
    # The book's Cart/Pole and Puddle World experiments are NOT reproduced.
    for ax, task in ((axes[1, 0], "Cart/Pole control"), (axes[1, 1], "Puddle World")):
        ax.set_axis_off()
        ax.text(0.5, 0.5,
                f"{task}\n\nnot reproduced in this repository\n(no data plotted)",
                ha="center", va="center", transform=ax.transAxes,
                fontsize=10, color="0.35")
    fig.suptitle("S&B (2nd ed.), Fig. 12.14: effect of $\\lambda$ on performance\n"
                 "(partial reproduction: only the random-walk and "
                 "mountain-car panels contain data)", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


FIGURES = [
    FigureSpec(
        id="ch12.random_walk", chapter=12,
        compute="chapter_12.figure_experiments.random_walk_lambda_curves",
        plot="chapter_12.figures.generate_figures.plot_walk_figures",
        presets={"smoke": {"repeats": 2, "n_episodes": 3},
                 "quick": {"repeats": 5, "n_episodes": 10},
                 "book": {"repeats": 25, "n_episodes": 100,
                          "seeds": (0, 1, 2, 3)}},
        outputs=("fig_12_3_offline_lambda_return.png", "fig_12_6_td_lambda.png",
                 "fig_12_8_true_online_td_lambda.png"),
        fidelity="book",
        source="Book averages over 100 repetitions (chapter README).",
        label="Figs. 12.3/12.6/12.8 random walk",
    ),
    FigureSpec(
        id="ch12.mountain_car", chapter=12,
        compute="chapter_12.figure_experiments.mountain_car_lambda_curves",
        plot="chapter_12.figures.generate_figures.plot_mountain_car_figures",
        presets={"smoke": {"episodes": 25}, "quick": {"episodes": 200},
                 "book": {"episodes": 200}},
        outputs=("fig_12_10_sarsa_lambda_mountain_car.png",
                 "fig_12_11_sarsa_lambda_variants.png"),
        source="Mountain Car task settings are not printed; illustrative.",
        label="Figs. 12.10/12.11 Mountain Car",
    ),
    FigureSpec(
        id="ch12.example_12_1_td_lambda", chapter=12,
        compute="chapter_12.solution.plot_td_lambda_random_walk",
        presets={"smoke": {"runs": 2, "n_episodes": 10},
                 "quick": {"runs": 50, "n_episodes": 100},
                 "book": {"runs": 50, "n_episodes": 100}},
        outputs=("example_12_1_td_lambda_random_walk.png",), mode="asset",
        source="Legacy illustrative PNG: original settings/title are not reproducible.",
        label="Example 12.1 TD(lambda) random walk (preserved asset)",
    ),
    FigureSpec(
        id="ch12.example_12_2_watkins_q_lambda", chapter=12,
        compute="chapter_12.solution.plot_watkins_q_lambda_random_walk",
        presets={"smoke": {"runs": 2, "n_episodes": 20},
                 "quick": {"runs": 20, "n_episodes": 150},
                 "book": {"runs": 20, "n_episodes": 150}},
        outputs=("example_12_2_watkins_q_lambda.png",), mode="asset",
        source="Legacy illustrative PNG: original settings/title are not reproducible.",
        label="Example 12.2 Watkins Q(lambda) random walk (preserved asset)",
    ),
    FigureSpec(
        id="ch12.fig_12_14", chapter=12,
        compute="chapter_12.figures.generate_figures.compute_12_14",
        presets={"smoke": {"repeats": 2, "n_episodes": 3, "car_episodes": 25},
                 "quick": {"repeats": 5, "n_episodes": 10, "car_episodes": 200},
                 "book": {"repeats": 5, "n_episodes": 10, "car_episodes": 200}},
        outputs=("fig_12_14_lambda_effects.png",), mode="image",
        source="Only 2 of 4 book panels are reproducible; illustrative partial.",
        label="Fig. 12.14 lambda effects (partial)",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(12, FIGURES)


if __name__ == "__main__":
    main()
