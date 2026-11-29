"""Regenerate the Chapter 4 figures (run from the repository root).

Usage::

    python chapter_04/figures/generate_figures.py              # quick scale
    python chapter_04/figures/generate_figures.py --scale book # opt-in

Fig. 4.2/4.3 are illustrative: the book prints the DP algorithms but not the
exact plots' numeric settings. Fig. 4.1 uses the printed 4x4 gridworld settings.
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
        id="ch04.fig_4_1_policy_evaluation",
        chapter=4,
        compute="chapter_04.solution.plot_figure_4_1",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("fig_4_1_policy_evaluation.png",),
        mode="image",
        fidelity="book",
        source=(
            "Book Fig. 4.1 prints the 4x4 gridworld, random policy, gamma=1, "
            "and k=0,1,2,3,10,infinity (local PDF p. 6)."
        ),
        label="Fig. 4.1 iterative policy evaluation convergence",
    ),
    FigureSpec(
        id="ch04.jacks_car_rental",
        chapter=4,
        compute="chapter_04.solution.plot_jacks_car_rental",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("fig_4_2_jacks_car_rental.png",),
        mode="image",
        fidelity="illustrative",
        source="Book Fig. 4.2 prints no reproducible numeric settings.",
        label="Fig. 4.2 Jack's car rental",
    ),
    FigureSpec(
        id="ch04.gamblers_problem",
        chapter=4,
        compute="chapter_04.solution.plot_gamblers_problem",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("fig_4_3_gamblers_problem.png",),
        mode="image",
        fidelity="illustrative",
        source="Book Fig. 4.3 prints no reproducible numeric settings.",
        label="Fig. 4.3 gambler's problem",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(4, FIGURES)


if __name__ == "__main__":
    main()
