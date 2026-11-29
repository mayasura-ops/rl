"""Regenerate the Chapter 13 figures (run from any directory).

Usage::

    python chapter_13/figures/generate_figures.py              # quick scale
    python chapter_13/figures/generate_figures.py --scale book # opt-in

The book's short-corridor figure identity cannot be verified against the local
PDF summary, so both plots stay illustrative at every scale.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from scripts.figure_scale import FigureSpec, run_chapter  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def plot_13_1(data, paths, settings, spec) -> None:
    """Render the short-corridor value curve from cached data."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    p_star = float(data["p_star"])
    v_star = float(data["v_star"])
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.plot(data["ps"], data["vals"], lw=2.0, color="tab:blue",
            label=r"closed form $V_1(p)$")
    ax.plot(data["mc_ps"], data["mc_vals"], "o", color="tab:orange",
            label="Monte-Carlo estimate")
    ax.axvline(p_star, color="tab:red", ls="--", lw=1.0,
               label=rf"$p^* = 2-\sqrt{{2}} \approx {p_star:.3f}$")
    ax.plot([p_star], [v_star], "r*", ms=12)
    ax.set_xlabel(r"$p = P(\mathrm{right})$")
    ax.set_ylabel(r"start-state value $V_1(p)$")
    ax.set_title("S&B (2nd ed.), Sec. 13.1 / Example 13.1: short corridor (illustrative)")
    ax.set_ylim(top=-6.0)
    ax.legend()
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_13_2(data, paths, settings, spec) -> None:
    """Render the REINFORCE learning curves from cached data."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
    ax1.plot(data["episode"], data["p"], lw=1.5, color="tab:blue")
    ax1.axhline(float(data["p_star"]), color="tab:red", ls="--", lw=1.0,
                label=rf"$p^* \approx {float(data['p_star']):.3f}$")
    ax1.set_xlabel("Episode")
    ax1.set_ylabel(r"$\pi(\mathrm{right})$")
    ax1.set_title("Learned right-probability")
    ax1.legend()
    ax2.plot(data["episode"], data["v1"], lw=1.5, color="tab:green")
    ax2.set_xlabel("Episode")
    ax2.set_ylabel(r"$V_1(p)$ (closed form)")
    ax2.set_title("Implied start-state value")
    fig.suptitle("S&B (2nd ed.), Sec. 13.1 / Example 13.1: REINFORCE on the "
                 "short corridor (illustrative)")
    fig.tight_layout()
    fig.savefig(paths[0], dpi=150, bbox_inches="tight")
    plt.close(fig)


FIGURES = [
    FigureSpec(
        id="ch13.fig_13_1", chapter=13,
        compute="chapter_13.solution.figure_13_1_data",
        plot="chapter_13.figures.generate_figures.plot_13_1",
        presets={"smoke": {"n_mc": 50}, "quick": {"n_mc": 2000},
                 "book": {"n_mc": 2000}},
        outputs=("fig_13_1_short_corridor_value.png",),
        label="Fig. 13.1 short corridor value",
    ),
    FigureSpec(
        id="ch13.fig_13_2", chapter=13,
        compute="chapter_13.solution.figure_13_2_data",
        plot="chapter_13.figures.generate_figures.plot_13_2",
        presets={"smoke": {"episodes": 50}, "quick": {"episodes": 800},
                 "book": {"episodes": 800, "seeds": (0, 1, 2, 3)}},
        outputs=("fig_13_2_reinforce_short_corridor.png",),
        source="Book figure identity/settings unverified; illustrative.",
        label="Fig. 13.2 REINFORCE short corridor",
    ),
    FigureSpec(
        id="ch13.example_13_1_policy_gradient", chapter=13,
        compute="chapter_13.solution.plot_policy_gradient_comparison",
        presets={"smoke": {"episodes": 20, "runs": 3},
                 "quick": {"episodes": 200, "runs": 30},
                 "book": {"episodes": 200, "runs": 30}},
        outputs=("example_13_1_policy_gradient_demo.png",), mode="asset",
        source="Legacy illustrative PNG: original episode count/title are not reproducible.",
        label="Example 13.1 policy-gradient comparison (preserved asset)",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(13, FIGURES)


if __name__ == "__main__":
    main()
