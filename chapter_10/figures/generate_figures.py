"""Regenerate Chapter 10 figures (book Chapter 10, On-policy Control).

Run from the repository root::

    python chapter_10/figures/generate_figures.py              # quick scale
    python chapter_10/figures/generate_figures.py --scale book # opt-in

Fig. 10.5 is book-faithful at 2M access-control steps (printed in the book).
The Mountain Car figures keep repository-scale episodes because the book does
not print exact episode counts.
"""

import os
import sys

import matplotlib

matplotlib.use("Agg")

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

import matplotlib.pyplot as plt  # noqa: E402

from scripts.figure_scale import FigureSpec, run_chapter  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def plot_10_1(data, paths, settings, spec) -> None:
    """Cost-to-go snapshots from cached weights."""
    fig, axes = plt.subplots(2, 2, figsize=(11, 7))
    for ax, (episode, snapshot) in zip(
            axes.ravel(), sorted(data["snapshots"].items(), key=lambda kv: int(kv[0]))):
        positions = snapshot["0"] if isinstance(snapshot, dict) else snapshot[0]
        velocities = snapshot["1"] if isinstance(snapshot, dict) else snapshot[1]
        grid = snapshot["2"] if isinstance(snapshot, dict) else snapshot[2]
        im = ax.pcolormesh(positions, velocities, grid.T, shading="auto", cmap="viridis")
        ax.set_title(f"Episode {episode}")
        ax.set_xlabel("Position")
        ax.set_ylabel("Velocity")
        fig.colorbar(im, ax=ax, shrink=0.8)
    fig.suptitle("S&B (2nd ed.), Fig. 10.1: Mountain Car cost-to-go "
                 "$-max_a q(s,a)$\nillustrative reproduction (task diagram omitted)",
                 fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def _mountain_car_axis(ax, settings, episodes: int) -> None:
    """Book-documented log scale for Figs 10.2/10.3, with readable ticks.

    The printed figures use a log y-axis with ticks 100/200/400/1000 and an
    x-axis running to 500 episodes; plain ScalarFormatter avoids matplotlib's
    scientific-notation labels (2 x 10^2, 9 x 10^1) that distorted the view.
    """
    ax.set_yscale("log")
    ax.yaxis.set_major_formatter(matplotlib.ticker.ScalarFormatter())
    if settings.get("_scale") == "book":
        ax.set_yticks([100, 200, 400, 1000])
        ax.set_ylim(90, 1100)
        ax.set_xlim(0, 500)
    else:
        ax.set_yticks([100, 200])
        ax.set_ylim(bottom=80)
        ax.set_xlim(0, episodes)


def plot_10_2(data, paths, settings, spec) -> None:
    """Semi-gradient Sarsa learning curves from cached data."""
    fig, ax = plt.subplots(figsize=(8, 5))
    for alpha, lengths in data["curves"].items():
        ax.plot(range(1, len(lengths) + 1), lengths,
                label=f"$\\alpha={float(alpha) / 8:.3f}$")
    ax.set_xlabel("Episode")
    ax.set_ylabel("Steps per episode")
    episodes = int(settings["episodes"])
    _mountain_car_axis(ax, settings, episodes)
    ax.legend(fontsize=8)
    suffix = ("book scale: 100 runs, 500 episodes" if settings.get("_scale") == "book"
              else f"illustrative reproduction ({episodes} episodes)")
    ax.set_title("S&B (2nd ed.), Fig. 10.2: Mountain Car, semi-gradient Sarsa\n" + suffix)
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_10_3(data, paths, settings, spec) -> None:
    """n = 1 vs n = 8 curves from cached data."""
    fig, ax = plt.subplots(figsize=(8, 5))
    for n, lengths in data["curves"].items():
        ax.plot(range(1, len(lengths) + 1), lengths, label=f"n={n}")
    ax.set_xlabel("Episode")
    ax.set_ylabel("Steps per episode")
    episodes = int(settings["episodes"])
    _mountain_car_axis(ax, settings, episodes)
    ax.legend(fontsize=8)
    suffix = ("book scale: 100 runs, 500 episodes" if settings.get("_scale") == "book"
              else f"illustrative reproduction ({episodes} episodes)")
    ax.set_title("S&B (2nd ed.), Fig. 10.3: one-step vs n-step semi-gradient Sarsa\n" + suffix)
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_10_4(data, paths, settings, spec) -> None:
    """Alpha x n grid from cached data."""
    fig, ax = plt.subplots(figsize=(8, 5))
    for i, n in enumerate(data["ns"]):
        ax.plot([float(a) * 8 for a in data["alphas"]], data["grid"][i],
                "o-", label=f"n={int(n)}")
    ax.set_xscale("log")
    alpha_ticks = [float(a) * 8 for a in data["alphas"]]
    ax.set_xticks(alpha_ticks)
    ax.xaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter("%g"))
    ax.set_xlabel("$\\alpha \\times$ number of tilings (8), log scale")
    ax.set_ylabel("Steps per episode (first 50)")
    # The book prints y ticks 220-300 for its own run, but this repo's averaged
    # grid lies near 193-200; a fixed book range would clip the data. Keep
    # automatic y limits and claim only the printed log-alpha scale.
    ax.legend(fontsize=8)
    suffix = ("book scale: first 50 episodes, 100 runs"
              if settings.get("_scale") == "book" else "illustrative, reduced")
    ax.set_title("S&B (2nd ed.), Fig. 10.4: effect of $\\alpha$ and $n$ on\n"
                 f"early Mountain Car performance ({suffix})")
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_10_5(data, paths, settings, spec) -> None:
    """Access-control policy/value heatmaps from cached data."""
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))
    im0 = axes[0].imshow(data["policy"], origin="lower", cmap="Set1",
                         interpolation="nearest")
    axes[0].set_title("Learned policy (0=reject, 1=high, 2=low)")
    fig.colorbar(im0, ax=axes[0], shrink=0.8)
    im1 = axes[1].imshow(data["value"], origin="lower", cmap="viridis",
                         interpolation="nearest")
    axes[1].set_title("Value of best action")
    fig.colorbar(im1, ax=axes[1], shrink=0.8)
    for ax in axes:
        ax.set_xlabel("Low-priority waiting")
        ax.set_ylabel("High-priority waiting")
    steps = int(settings.get("n_steps", 20_000))
    shown = f"{steps // 1000}k" if steps < 1_000_000 else f"{steps // 1_000_000}M"
    suffix = "" if settings.get("_scale") == "book" else "illustrative reproduction "
    fig.suptitle("S&B (2nd ed.), Fig. 10.5: access-control queuing, differential "
                 f"Sarsa\n{suffix}({shown} steps; book: 2M)", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.90))
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


FIGURES = [
    FigureSpec(
        id="ch10.fig_10_1", chapter=10,
        compute="chapter_10.figure_experiments.figure_10_1_data",
        plot="chapter_10.figures.generate_figures.plot_10_1",
        presets={"smoke": {"episodes": 20}, "quick": {"episodes": 300},
                 "book": {"episodes": 300}},
        outputs=("fig_10_1_cost_to_go.png",),
        source="Book Fig. 10.1 prints no episode numbers; illustrative.",
        label="Fig. 10.1 Mountain Car cost-to-go",
    ),
    FigureSpec(
        id="ch10.fig_10_2", chapter=10,
        compute="chapter_10.figure_experiments.figure_10_2_data",
        plot="chapter_10.figures.generate_figures.plot_10_2",
        presets={"smoke": {"episodes": 20}, "quick": {"episodes": 300},
                 "book": {"episodes": 500, "seeds": tuple(range(100))}},
        outputs=("fig_10_2_mountain_car_alpha.png",),
        fidelity="book",
        source=("Fig. 10.2 (PDF p.246): log y-axis, ticks 100/200/400/1000, "
                "x to 500 episodes, averaged over 100 runs. Book footnote notes "
                "the printed data used semi-gradient Sarsa(lambda); this repo "
                "uses semi-gradient Sarsa."),
        label="Fig. 10.2 Mountain Car alpha curves",
    ),
    FigureSpec(
        id="ch10.fig_10_3", chapter=10,
        compute="chapter_10.figure_experiments.figure_10_3_data",
        plot="chapter_10.figures.generate_figures.plot_10_3",
        presets={"smoke": {"episodes": 20}, "quick": {"episodes": 300},
                 "book": {"episodes": 500, "seeds": tuple(range(100))}},
        outputs=("fig_10_3_nstep_mountain_car.png",),
        fidelity="book",
        source=("Fig. 10.3 (PDF p.248): log y-axis, ticks 100/200/400/1000, "
                "x to 500 episodes, averaged over 100 runs; alpha=0.5/8 (n=1) "
                "and 0.3/8 (n=8)."),
        label="Fig. 10.3 n-step Mountain Car",
    ),
    FigureSpec(
        id="ch10.fig_10_4", chapter=10,
        compute="chapter_10.figure_experiments.figure_10_4_data",
        plot="chapter_10.figures.generate_figures.plot_10_4",
        presets={"smoke": {"episodes": 10}, "quick": {"episodes": 50},
                 "book": {"episodes": 50, "seeds": tuple(range(100))}},
        outputs=("fig_10_4_alpha_n_grid.png",),
        fidelity="book",
        source=("Fig. 10.4 (PDF p.270): selected alpha values on a log x-axis; "
                "y = steps in first 50 episodes averaged over 100 runs; y ticks "
                "220/240/260/280/300."),
        label="Fig. 10.4 alpha x n grid",
    ),
    FigureSpec(
        id="ch10.fig_10_5", chapter=10,
        compute="chapter_10.figure_experiments.figure_10_5_data",
        plot="chapter_10.figures.generate_figures.plot_10_5",
        presets={"smoke": {"n_steps": 2_000}, "quick": {"n_steps": 20_000},
                 "book": {"n_steps": 500_000, "seeds": (0, 1, 2, 3)}},
        outputs=("fig_10_5_access_control.png",),
        fidelity="book",
        source="Fig. 10.5: book uses 2M access-control steps (4 seeds x 500k).",
        label="Fig. 10.5 access-control queuing",
    ),
    FigureSpec(
        id="ch10.example_10_1_access_control", chapter=10,
        compute="chapter_10.solution.plot_figure_10_access_control",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("example_10_1_access_control.png",), mode="image",
        label="Example 10.1 access-control average reward",
    ),
    FigureSpec(
        id="ch10.example_10_2_mountain_car", chapter=10,
        compute="chapter_10.solution.plot_figure_10_mountain_car",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("example_10_2_mountain_car.png",), mode="image",
        label="Example 10.2 Mountain Car Sarsa",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(10, FIGURES)


if __name__ == "__main__":
    main()
