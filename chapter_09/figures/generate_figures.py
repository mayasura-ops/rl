"""Regenerate Chapter 9 figures (book Chapter 9, On-policy Prediction).

Run from the repository root::

    python chapter_09/figures/generate_figures.py              # quick scale
    python chapter_09/figures/generate_figures.py --scale book # opt-in

The book prints the 1000-state random walk for Figs. 9.1/9.2/9.5/9.10; the
number of episodes/repetitions is not printed, so those remain repository
settings and are recorded in the manifest.
"""

import ast
import os
import sys

import matplotlib

matplotlib.use("Agg")

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

import matplotlib.pyplot as plt  # noqa: E402

from scripts.figure_scale import FigureSpec, run_chapter  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def plot_9_1(data, paths, settings, spec) -> None:
    """Render Fig. 9.1 from cached state-aggregation MC data."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
    axes[0].plot(data["states"], data["true"], label="true $v_\\pi$", color="k")
    axes[0].plot(data["states"], data["approx"], label="MC estimate (aggregation)")
    axes[0].set_xlabel("State")
    axes[0].set_ylabel("Value")
    axes[0].legend(fontsize=8)
    axes[0].set_title("True vs approximate value")
    axes[1].plot(data["states"], data["mu"])
    axes[1].set_xlabel("State")
    axes[1].set_ylabel("$\\mu(s)$")
    axes[1].set_title("State distribution (empirical)")
    states = int(data["n_states"])
    fig.suptitle("S&B (2nd ed.), Fig. 9.1: state aggregation, gradient Monte Carlo\n"
                 f"illustrative reproduction ({states} states; book: 1000)", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.90))
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_9_2(data, paths, settings, spec) -> None:
    """Render Fig. 9.2 from cached state-aggregation TD data."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
    axes[0].plot(data["states"], data["true"], label="true $v_\\pi$", color="k")
    axes[0].plot(data["states"], data["approx"], label="TD estimate")
    axes[0].set_xlabel("State")
    axes[0].set_ylabel("Value")
    axes[0].legend(fontsize=8)
    axes[0].set_title(f"Asymptotic values (best n={int(data['best_n'])})")
    for n, curve in sorted(data["curves"].items(), key=lambda kv: int(kv[0])):
        axes[1].plot(data["alphas"], curve, "o-", markersize=3, label=f"n={int(n)}")
    axes[1].set_xlabel("$\\alpha$")
    axes[1].set_ylabel("RMS error")
    axes[1].legend(fontsize=8)
    axes[1].set_title("Performance vs step size")
    states = int(data["n_states"])
    fig.suptitle("S&B (2nd ed.), Fig. 9.2: state aggregation with bootstrapping\n"
                 f"illustrative reproduction ({states} states; book: 1000)", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.90))
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_9_5(data, paths, settings, spec) -> None:
    """Render Fig. 9.5 from cached Fourier/polynomial curves."""
    fig, ax = plt.subplots(figsize=(8, 5))
    styles = {"fourier": "-", "polynomial": "--"}
    for key, curve in data["curves"].items():
        family, order = ast.literal_eval(key)
        ax.plot(range(1, len(curve) + 1), curve, styles[family],
                markersize=2, label=f"{family}, order {order}")
    ax.set_xlabel("Episodes")
    ax.set_ylabel("RMS error in value estimate")
    ax.legend(fontsize=8)
    ax.set_title("S&B (2nd ed.), Fig. 9.5: Fourier basis vs polynomials\n"
                 f"gradient Monte Carlo, illustrative reproduction "
                 f"({int(data['n_states'])} states)")
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_9_10(data, paths, settings, spec) -> None:
    """Render Fig. 9.10 from cached tiling curves."""
    fig, ax = plt.subplots(figsize=(8, 5))
    for n_tilings, curve in data["curves"].items():
        ax.plot(range(1, len(curve) + 1), curve,
                label=f"{n_tilings} tiling(s)", linewidth=1.5)
    ax.set_xlabel("Episodes")
    ax.set_ylabel("RMS error in value estimate")
    ax.legend(fontsize=8)
    ax.set_title("S&B (2nd ed.), Fig. 9.10: single vs multiple tilings\n"
                 f"gradient Monte Carlo, illustrative reproduction "
                 f"({int(data['n_states'])} states)")
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_9_3(data, paths, settings, spec) -> None:
    """Render Fig. 9.3 as four separate 1D Fourier cosine panels."""
    orders = data["orders"]
    fig, axes = plt.subplots(1, len(orders), figsize=(11.0, 3.2),
                             sharey=True)
    for ax, order, curve in zip(axes, orders, data["curves"]):
        ax.plot(data["x"], curve, color="black", linewidth=1.4)
        ax.set_title(f"$i={int(order)}$", fontsize=9)
        ax.set_xlim(0.0, 1.0)
        ax.set_ylim(-1.1, 1.1)
        ax.set_xticks([0.0, 1.0])
        ax.set_yticks([-1.0, 0.0, 1.0])
        ax.tick_params(labelsize=7)
    axes[0].set_ylabel(r"$x_i(s)=\cos(\pi i s)$", fontsize=9)
    fig.suptitle("S&B (2nd ed.), Fig. 9.3: one-dimensional Fourier cosine basis",
                 fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_9_4(data, paths, settings, spec) -> None:
    """Render Fig. 9.4 as six grayscale 2D Fourier cosine features."""
    fig, axes = plt.subplots(2, 3, figsize=(8.6, 6.0))
    extent = [float(data["x"][0]), float(data["x"][-1]),
              float(data["y"][0]), float(data["y"][-1])]
    for index, (ax, pair, feature) in enumerate(
        zip(axes.ravel(), data["pairs"], data["features"])
    ):
        ax.imshow(feature, origin="lower", extent=extent,
                  cmap="gray", aspect="equal")
        ax.set_title(
            rf"$c=({int(pair[0])},{int(pair[1])})^{{\mathsf{{T}}}}$",
            fontsize=9,
        )
        ax.set_xticks([0.0, 1.0])
        ax.set_yticks([0.0, 1.0])
        ax.tick_params(labelsize=7)
        if index >= 3:
            ax.set_xlabel("$s_1$", fontsize=8)
        if index % 3 == 0:
            ax.set_ylabel("$s_2$", fontsize=8)
    fig.suptitle("S&B (2nd ed.), Fig. 9.4: six two-dimensional Fourier features",
                 fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_9_8(data, paths, settings, spec) -> None:
    """Render Fig. 9.8 as examples (rows) by feature width (columns)."""
    widths = data["widths"]
    examples = data["examples"]
    fig, axes = plt.subplots(len(examples), len(widths),
                             figsize=(8.2, 10.0), sharex=True, sharey=True)
    for row, n_examples in enumerate(examples):
        for col, width in enumerate(widths):
            ax = axes[row, col]
            ax.plot(data["x"], data["target"], color="#5bc0de",
                    linewidth=1.0)
            ax.plot(data["x"], data["snapshots"][col, row], color="black",
                    linewidth=1.0)
            ax.set_ylim(-0.15, 1.15)
            ax.set_yticks([0.0, 1.0])
            ax.tick_params(labelsize=7)
            if col == 0:
                ax.set_ylabel(f"{int(n_examples)}", fontsize=8, rotation=0,
                              labelpad=20, va="center")
            if row == 0:
                label = ("Narrow" if width <= 0.06 else
                         "Medium" if width <= 0.2 else "Broad")
                ax.set_title(f"{label} features", fontsize=9)
            if row == len(examples) - 1:
                ax.set_xlabel("state", fontsize=8)
    fig.suptitle("S&B (2nd ed.), Fig. 9.8: feature width in coarse coding "
                 "(blue = desired function, black = learned)", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_9_11(data, paths, settings, spec) -> None:
    """Render Fig. 9.11 as four rows of four generalization patterns."""
    fig, axes = plt.subplots(4, 4, figsize=(8.8, 8.8))
    extent = [float(data["x"][0]), float(data["x"][-1]),
              float(data["y"][0]), float(data["y"][-1])]
    for offset_index, offset in enumerate(data["offset_vectors"]):
        for pattern_index in range(8):
            row = offset_index * 2 + pattern_index // 4
            col = pattern_index % 4
            ax = axes[row, col]
            ax.imshow(data["patterns"][offset_index, pattern_index],
                      origin="lower", extent=extent, cmap="gray_r",
                      vmin=0.0, vmax=1.0, aspect="equal")
            ax.plot([0.0], [0.0], marker="+", color="black", markersize=4,
                    markeredgewidth=0.8)
            ax.set_xticks([])
            ax.set_yticks([])
    fig.text(0.02, 0.75, "uniform offset (1,1)", rotation=90,
             va="center", fontsize=9)
    fig.text(0.02, 0.28, "asymmetric offset (1,3)", rotation=90,
             va="center", fontsize=9)
    fig.suptitle("S&B (2nd ed.), Fig. 9.11: strength of generalization "
                 "from a trained state (plus)", fontsize=11)
    fig.tight_layout(rect=(0.05, 0, 1, 0.95))
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_9_13(data, paths, settings, spec) -> None:
    """Render Fig. 9.13 from the 1D Gaussian RBF basis."""
    fig, ax = plt.subplots(figsize=(8.0, 4.0))
    for index, (center, curve) in enumerate(
        zip(data["centers"], data["curves"])
    ):
        ax.plot(data["x"], curve, color="black", linewidth=1.2)
        if index == len(data["centers"]) // 2:
            ax.axvline(center, color="#777777", linewidth=0.8,
                       linestyle=":")
            ax.annotate("$c_i$", xy=(center, 1.02), ha="center",
                        fontsize=9)
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.12)
    ax.set_xlabel("$s$")
    ax.set_ylabel("$x_i(s)$")
    ax.set_title("S&B (2nd ed.), Fig. 9.13: one-dimensional radial basis functions")
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


FIGURES = [
    FigureSpec(
        id="ch09.fig_9_3", chapter=9,
        compute="chapter_09.figure_experiments.figure_9_3_data",
        plot="chapter_09.figures.generate_figures.plot_9_3",
        presets={"smoke": {"n_points": 100},
                 "quick": {"n_points": 500},
                 "book": {"n_points": 1000}},
        outputs=("fig_9_3_fourier_1d.png",),
        fidelity="book",
        source="Book Fig. 9.3 prints the 1D Fourier cosine basis cos(pi*i*x), i=1..4 (local PDF p. 17).",
        label="Fig. 9.3 one-dimensional Fourier basis",
    ),
    FigureSpec(
        id="ch09.fig_9_4", chapter=9,
        compute="chapter_09.figure_experiments.figure_9_4_data",
        plot="chapter_09.figures.generate_figures.plot_9_4",
        presets={"smoke": {"n_points": 21},
                 "quick": {"n_points": 101},
                 "book": {"n_points": 201}},
        outputs=("fig_9_4_fourier_2d.png",),
        fidelity="book",
        source="Book Fig. 9.4 prints the six 2D Fourier features c=(0,1),(1,0),(1,1),(0,5),(2,5),(5,2) (local PDF p. 18).",
        label="Fig. 9.4 two-dimensional Fourier features",
    ),
    FigureSpec(
        id="ch09.fig_9_8", chapter=9,
        compute="chapter_09.figure_experiments.figure_9_8_data",
        plot="chapter_09.figures.generate_figures.plot_9_8",
        presets={"smoke": {"n_features": 10, "examples": (5, 10), "n_eval": 100},
                 "quick": {"n_features": 50, "examples": (10, 40, 160, 640), "n_eval": 300},
                 "book": {"n_features": 50, "examples": (10, 40, 160, 640, 2560, 10240), "n_eval": 500}},
        outputs=("fig_9_8_feature_width.png",),
        fidelity="illustrative",
        source=("Book Fig. 9.8/Example 9.3 prints ~50 interval features, alpha=0.2/n, "
                "and example counts 10..10240; the exact narrow/medium/broad widths are "
                "graphical only, so widths 0.04/0.12/0.32 are illustrative."),
        label="Fig. 9.8 coarse-coding feature width",
    ),
    FigureSpec(
        id="ch09.fig_9_11", chapter=9,
        compute="chapter_09.figure_experiments.figure_9_11_data",
        plot="chapter_09.figures.generate_figures.plot_9_11",
        presets={"smoke": {"n_tilings": 2, "tiles_per_tiling": 2, "n_points": 21},
                 "quick": {"n_tilings": 8, "tiles_per_tiling": 4, "n_points": 81},
                 "book": {"n_tilings": 8, "tiles_per_tiling": 4, "n_points": 121}},
        outputs=("fig_9_11_tile_offsets.png",),
        fidelity="book",
        source="Book Fig. 9.11 prints eight tilings and offset vectors (1,1) and (1,3) (local PDF p. 24).",
        label="Fig. 9.11 tile-offset generalization patterns",
    ),
    FigureSpec(
        id="ch09.fig_9_13", chapter=9,
        compute="chapter_09.figure_experiments.figure_9_13_data",
        plot="chapter_09.figures.generate_figures.plot_9_13",
        presets={"smoke": {"n_points": 100},
                 "quick": {"n_points": 500},
                 "book": {"n_points": 1000}},
        outputs=("fig_9_13_rbf.png",),
        fidelity="book",
        source="Book Fig. 9.13 prints the one-dimensional Gaussian RBF basis (local PDF p. 26).",
        label="Fig. 9.13 one-dimensional radial basis functions",
    ),
    FigureSpec(
        id="ch09.fig_9_1", chapter=9,
        compute="chapter_09.figure_experiments.figure_9_1_data",
        plot="chapter_09.figures.generate_figures.plot_9_1",
        presets={"smoke": {"n_states": 20, "episodes": 5},
                 "quick": {"n_states": 100, "episodes": 30},
                 "book": {"n_states": 1000, "episodes": 30,
                          "seeds": (0, 1, 2, 3)}},
        outputs=("fig_9_1_state_aggregation_mc.png",),
        fidelity="book",
        source="Fig. 9.1 caption: 1000-state random walk (local PDF).",
        label="Fig. 9.1 state aggregation MC",
    ),
    FigureSpec(
        id="ch09.fig_9_2", chapter=9,
        compute="chapter_09.figure_experiments.figure_9_2_data",
        plot="chapter_09.figures.generate_figures.plot_9_2",
        presets={"smoke": {"n_states": 20, "episodes": 4, "repeats": 2},
                 "quick": {"n_states": 100, "episodes": 12, "repeats": 3},
                 "book": {"n_states": 1000, "episodes": 12, "repeats": 3,
                          "seeds": (0, 1, 2, 3)}},
        outputs=("fig_9_2_state_aggregation_td.png",),
        fidelity="book",
        source="Fig. 9.2 caption: 1000-state random walk (local PDF).",
        label="Fig. 9.2 state aggregation TD",
    ),
    FigureSpec(
        id="ch09.fig_9_5", chapter=9,
        compute="chapter_09.figure_experiments.figure_9_5_data",
        plot="chapter_09.figures.generate_figures.plot_9_5",
        presets={"smoke": {"n_states": 20, "episodes": 4},
                 "quick": {"n_states": 100, "episodes": 15},
                 "book": {"n_states": 1000, "episodes": 15,
                          "seeds": (0, 1, 2, 3)}},
        outputs=("fig_9_5_fourier_vs_polynomial.png",),
        fidelity="book",
        source="Fig. 9.5 caption: 1000-state random walk (local PDF).",
        label="Fig. 9.5 Fourier vs polynomials",
    ),
    FigureSpec(
        id="ch09.fig_9_10", chapter=9,
        compute="chapter_09.figure_experiments.figure_9_10_data",
        plot="chapter_09.figures.generate_figures.plot_9_10",
        presets={"smoke": {"n_states": 20, "episodes": 4},
                 "quick": {"n_states": 100, "episodes": 15},
                 "book": {"n_states": 1000, "episodes": 15,
                          "seeds": (0, 1, 2, 3)}},
        outputs=("fig_9_10_tilings.png",),
        fidelity="book",
        source="Fig. 9.10 caption: 1000-state random walk (local PDF).",
        label="Fig. 9.10 single vs multiple tilings",
    ),
    FigureSpec(
        id="ch09.example_9_1_wavelength", chapter=9,
        compute="chapter_09.solution.plot_figure_9_wavelength",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("example_9_1_wavelength_fourier.png",), mode="image",
        label="Example 9.1 wavelength / Fourier basis",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(9, FIGURES)


if __name__ == "__main__":
    main()
