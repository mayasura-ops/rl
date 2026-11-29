"""Regenerate the Chapter 3 figures (run from the repository root).

Usage::

    python chapter_03/figures/generate_figures.py              # quick scale
    python chapter_03/figures/generate_figures.py --scale book # opt-in

All figure specifications use the shared runner in ``scripts/figure_scale.py``.
The book prints no exact data for this diagram, so fidelity is illustrative.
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
        id="ch03.recycling_robot",
        chapter=3,
        compute="chapter_03.solution.plot_recycling_robot_example",
        presets={
            "smoke": {"seed": 0},
            "quick": {"seed": 0},
            "book": {"seed": 0},
        },
        outputs=("fig_3_3_recycling_robot.png",),
        mode="image",
        fidelity="illustrative",
        source="Book Fig. 3.3 prints no settings/data; illustrative diagram.",
        label="Fig. 3.3 recycling robot",
    ),
    FigureSpec(
        id="ch03.gridworld_example", chapter=3,
        compute="chapter_03.solution.plot_example_3_5_gridworld",
        presets={scale: {} for scale in ("smoke", "quick", "book")},
        outputs=("fig_3_5_gridworld.png",), mode="image",
        label="Example 3.5 gridworld",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(3, FIGURES)


if __name__ == "__main__":
    main()
