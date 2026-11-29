"""Regenerate the audited Chapter 2 figure that was missing from the repo.

Run from the repository root::

    python chapter_02/figures/generate_figures.py
    python chapter_02/figures/generate_figures.py --scale book

The older Figs. 2.1--2.5 are preserved as legacy assets outside the runner;
Fig. 2.6 is generated here because its printed parameter study is reproducible.
"""

import os
import sys

import matplotlib

matplotlib.use("Agg")

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from scripts.figure_scale import FigureSpec, run_chapter  # noqa: E402

FIGURES = [
    FigureSpec(
        id="ch02.fig_2_6_parameter_study",
        chapter=2,
        compute="chapter_02.solution.plot_figure_2_6",
        presets={
            "smoke": {"runs": 10},
            "quick": {"runs": 200},
            "book": {"runs": 2000},
        },
        outputs=("fig_2_6_parameter_study.png",),
        mode="image",
        fidelity="book",
        source=(
            "Book Fig. 2.6 caption/body: parameters varied by factors of two on "
            "a log axis, average reward over the first 1000 steps (local PDF p. 19)."
        ),
        label="Fig. 2.6 parameter study of bandit algorithms",
    ),
]


def main() -> None:
    """Generate the chapter figure at quick scale (book scale is opt-in)."""
    run_chapter(2, FIGURES)


if __name__ == "__main__":
    main()
