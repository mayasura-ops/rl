"""Regenerate the Chapter 5 figures (run from the repository root).

Usage::

    python chapter_05/figures/generate_figures.py              # quick scale
    python chapter_05/figures/generate_figures.py --scale book # opt-in

The book does not print machine-readable data for these plots; the run counts
below are the repository's published choices and are recorded in the manifest.
"""

import os
import sys

import matplotlib

matplotlib.use("Agg")

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from scripts.figure_scale import FigureSpec, run_chapter  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

FIGURES = [
    FigureSpec(
        id="ch05.blackjack_value",
        chapter=5,
        compute="chapter_05.solution.plot_blackjack_value_functions",
        presets={"smoke": {"n_episodes": 500}, "quick": {}, "book": {}},
        outputs=("fig_5_1_blackjack_value.png",),
        mode="image",
        source="Book Fig. 5.1 prints no numeric settings; illustrative.",
        label="Fig. 5.1 Blackjack value functions",
    ),
    FigureSpec(
        id="ch05.blackjack_optimal",
        chapter=5,
        compute="chapter_05.solution.plot_blackjack_optimal",
        presets={"smoke": {"n_episodes": 500}, "quick": {"n_episodes": 500_000},
                 "book": {"n_episodes": 500_000}},
        outputs=("fig_5_2_blackjack_optimal.png",),
        mode="image",
        source="Chapter README records 500k MC episodes; illustrative reproduction.",
        label="Fig. 5.2 Blackjack optimal policy",
    ),
    FigureSpec(
        id="ch05.importance_sampling",
        chapter=5,
        compute="chapter_05.solution.plot_importance_sampling",
        presets={"smoke": {"n_runs": 5, "max_episodes": 500, "ref_episodes": 5000},
                 "quick": {"n_runs": 100},
                 "book": {"n_runs": 100}},
        outputs=("fig_5_3_importance_sampling.png",),
        mode="image",
        source="Reference value uses 200k first-visit MC episodes; book reports ~-0.277.",
        label="Fig. 5.3 importance sampling",
    ),
    FigureSpec(
        id="ch05.ordinary_is_unstable",
        chapter=5,
        compute="chapter_05.solution.plot_ordinary_is_unstable",
        presets={"smoke": {"n_runs": 3, "max_episodes": 1_000},
                 "quick": {"n_runs": 10, "max_episodes": 1_000_000},
                 "book": {"n_runs": 10, "max_episodes": 1_000_000}},
        outputs=("fig_5_4_ordinary_is_unstable.png",),
        mode="image",
        source="Ordinary importance sampling has infinite variance in the book; illustrative.",
        label="Fig. 5.4 ordinary importance sampling is unstable",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(5, FIGURES)


if __name__ == "__main__":
    main()
