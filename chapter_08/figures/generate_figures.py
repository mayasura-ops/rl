"""Regenerate all Chapter 8 figures.

Run from the repository root::

    python chapter_08/figures/generate_figures.py              # quick scale
    python chapter_08/figures/generate_figures.py --scale book # opt-in

File names use the figure numbers of Sutton & Barto, 2nd ed. (verified against
the local book PDF). The book prints no maze coordinates, reward model or kappa,
so these remain illustrative reproductions at every scale.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from chapter_08.solution import plot_changing_maze  # noqa: E402
from scripts.figure_scale import FigureSpec, run_chapter  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def plot_blocking_maze(save_path=None, seed=0, runs=5, **_settings):
    """Top-level, picklable wrapper for the illustrative blocking maze."""
    return plot_changing_maze("blocking", 1000, 4000, save_path=save_path,
                              seed=seed, runs=runs)


def plot_shortcut_maze(save_path=None, seed=0, runs=5, **_settings):
    """Top-level, picklable wrapper for the illustrative shortcut maze."""
    return plot_changing_maze("shortcut", 3000, 6000, save_path=save_path,
                              seed=seed, runs=runs)


FIGURES = [
    FigureSpec(
        id="ch08.fig_8_3_dyna_q", chapter=8,
        compute="chapter_08.solution.plot_figure_8_3_dyna_maze",
        presets={"smoke": {"runs": 2, "n_episodes": 5},
                 "quick": {"runs": 10, "n_episodes": 30},
                 "book": {"runs": 10, "n_episodes": 30}},
        outputs=("fig_8_3_dyna_q.png",), mode="image",
        source="Example 8.1 maze coordinates are not printed; illustrative.",
        label="Fig. 8.3 Dyna-Q maze",
    ),
    FigureSpec(
        id="ch08.fig_8_4_policies", chapter=8,
        compute="chapter_08.solution.plot_figure_8_4_policies",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("fig_8_4_policies.png",), mode="image",
        label="Fig. 8.4 policies halfway through episode 2",
    ),
    FigureSpec(
        id="ch08.example_8_2_blocking", chapter=8,
        compute="chapter_08.figures.generate_figures.plot_blocking_maze",
        presets={"smoke": {"runs": 2}, "quick": {"runs": 5}, "book": {"runs": 5}},
        outputs=("example_8_2_blocking_maze.png",), mode="image",
        source="Fig. 8.5 layout not printed; kept as example_8_2 (illustrative).",
        label="Example 8.2 blocking maze (not Fig. 8.5)",
    ),
    FigureSpec(
        id="ch08.example_8_3_shortcut", chapter=8,
        compute="chapter_08.figures.generate_figures.plot_shortcut_maze",
        presets={"smoke": {"runs": 2}, "quick": {"runs": 5}, "book": {"runs": 5}},
        outputs=("example_8_3_shortcut_maze.png",), mode="image",
        source="Fig. 8.6 layout not printed; kept as example_8_3 (illustrative).",
        label="Example 8.3 shortcut maze (not Fig. 8.6)",
    ),
    FigureSpec(
        id="ch08.fig_8_7_backup", chapter=8,
        compute="chapter_08.solution.plot_figure_8_7_backup_diagrams",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("fig_8_7_backup_diagrams.png",), mode="image",
        label="Fig. 8.7 backup diagrams",
    ),
    FigureSpec(
        id="ch08.fig_8_8_update_efficiency", chapter=8,
        compute="chapter_08.solution.plot_figure_8_8_update_efficiency",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("fig_8_8_update_efficiency.png",), mode="image",
        label="Fig. 8.8 expected vs sample updates",
    ),
    FigureSpec(
        id="ch08.fig_8_9_trajectory", chapter=8,
        compute="chapter_08.solution.plot_figure_8_9_trajectory_sampling",
        presets={"smoke": {"tasks": 2}, "quick": {"tasks": 10}, "book": {"tasks": 10}},
        outputs=("fig_8_9_trajectory_sampling.png",), mode="image",
        source="Trajectory-sampling reward model is not printed; illustrative.",
        label="Fig. 8.9 trajectory sampling",
    ),
    FigureSpec(
        id="ch08.fig_8_10_heuristic", chapter=8,
        compute="chapter_08.solution.plot_figure_8_10_heuristic_search",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("fig_8_10_heuristic_search.png",), mode="image",
        label="Fig. 8.10 heuristic search",
    ),
    FigureSpec(
        id="ch08.example_8_4_scaling", chapter=8,
        compute="chapter_08.solution.plot_example_8_4_scaling",
        presets={"smoke": {"repeats": 1, "max_steps": 200},
                 "quick": {"repeats": 3, "max_steps": 1200},
                 "book": {"repeats": 3, "max_steps": 1200}},
        outputs=("example_8_4_scaling.png",), mode="image",
        label="Example 8.4 scaling",
    ),
    FigureSpec(
        id="ch08.example_8_5_rod", chapter=8,
        compute="chapter_08.rod.plot_example_8_5_rod",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("example_8_5_rod.png",), mode="image",
        label="Example 8.5 rod",
    ),
    FigureSpec(
        id="ch08.example_8_6_rtdp", chapter=8,
        compute="chapter_08.rtdp.plot_example_8_6_rtdp",
        presets={"smoke": {}, "quick": {}, "book": {}},
        outputs=("example_8_6_rtdp_racetrack.png",), mode="image",
        source="Small racetrack (707 states) vs the book's 9,115; illustrative.",
        label="Example 8.6 RTDP racetrack",
    ),
]


def main() -> None:
    """Generate the chapter figures at quick scale (book scale is opt-in)."""
    run_chapter(8, FIGURES)


if __name__ == "__main__":
    main()
