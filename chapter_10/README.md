# Chapter 10 — On-policy Control with Approximation

> Reference implementation of Sutton & Barto's
> _Reinforcement Learning: An Introduction_ (2nd Edition), Chapter 10

## Overview
On-policy control with function approximation: episodic semi-gradient Sarsa on
the Mountain Car task (tile coding) and average-reward differential
semi-gradient Sarsa on the continuing Access-Control Queuing problem.

## Exercises and Solutions

- [exercises.md](exercises.md) — Exercises 10.1–10.5 derived from Sections
  10.1–10.3 with solutions, derivations, and coding pointers
  (`EpisodicSemiGradientSarsaAgent`, `mountain_car_features`, `run_mountain_car`,
  `DifferentialSarsaAgent`, `AccessControlQueue`, `run_access_control`).

## Algorithms Implemented
- [x] Episodic semi-gradient Sarsa, linear, tile coding (`EpisodicSemiGradientSarsaAgent`) ✅
- [x] Mountain Car training loop (`run_mountain_car`) ✅
- [x] Average-reward differential semi-gradient Sarsa (`DifferentialSarsaAgent`) ✅
- [x] Access-Control Queuing environment and training (`AccessControlQueue`,
       `run_access_control`) ✅

## Book Reference
- Section 10.1: Episodic semi-gradient control (Example 10.1 — Mountain Car)
- Sections 10.2/10.3: The average-reward setting (Example 10.2 — Access-Control
  Queuing)
- Section 9.4.3: Tile coding (shared; implemented in `chapter_09.solution.TileCoder`)

## Not implemented (with justification)
- **Continuing (non-episodic) n-step differential Sarsa beyond 1 step** — the
  differential target with n-step returns is the same idea unrolled; the 1-step
  version here is enough to demonstrate the setting and keeps the code exact.
- **Nonlinear approximation (neural networks) for Mountain Car** — descoped with
  the same justification as Chapter 9.

## Jupyter notebooks

The notebooks are the authoritative learning artifacts. Each is a
self-contained inline copy: no imports from `chapter_10` or `rl_envs`, every
parameter (`α`, `γ`, tile counts, step limits, reward scales) explained in a
local docstring, every pseudocode block preceded by its verbatim numbered
steps and a plain-language explanation, and every chart rendered inline from
one central `SEED / RUNS / STEPS / SCALE` block. The `.py` files remain for the
root test suite and may drift.

- `notebooks/environments/control_tasks.ipynb` — inline `MountainCarEnv` and
  `AccessControlQueue` (service rewards +8/+1, Bernoulli arrivals p=0.5/0.6,
  capacity 10), one seeded transition sequence per task and an illustrative
  queue trace. No book figure is owned here.
- `notebooks/chapter_10/control_with_approximation.ipynb` — Algorithm 10.1
  (`EpisodicSemiGradientSarsaAgent` with 8 tilings of 8×8 tiles),
  `run_mountain_car`, `DifferentialSarsaAgent` and `run_access_control`. Owns
  **Sutton & Barto (2nd ed.), Fig. 10.1** (cost-to-go snapshots) plus the
  Example 10.1 episode-length curve and Example 10.2 average-reward curve,
  both labelled "Illustrative (not a book figure)".
- `notebooks/chapter_10/comparison.ipynb` — owns **Sutton & Barto (2nd ed.),
  Fig. 10.2** (α sweep), **Fig. 10.3** (n=1 vs n=8), **Fig. 10.4** (α × n
  grid) and **Fig. 10.5** (access-control policy/value heatmaps). These are
  parameter studies and stay out of the algorithm notebook.
- `notebooks/chapter_10/legacy_tests/` — the archived `chapter_10/tests/`
  suite (reference only). Root `tests/` is unchanged.

**Caveats.** Differential Sarsa is an average-reward method: it subtracts a
learned `r_bar` from each reward instead of discounting, because the queue is
a continuing task with no terminal state. **The book's 2M-step access-control
setting is reduced to 4,000 steps (`MC_STEPS`) in the notebooks**; Figs.
10.2–10.4 likewise use reduced episode counts and 2 seeds instead of the
book's 100-run, log-axis settings. Every deviation is stated beside the
corresponding chart. No PNGs, no `config/` entries and no `scripts/`
changes belong to this migration; there is no standalone `figures.ipynb`.
`bash scripts/run_notebooks.sh` re-executes **every** notebook, so back up
other chapters' outputs before using `--inplace`.

## Figures

Regenerate with `python chapter_10/figures/generate_figures.py` (default
`quick`). Figure numbers 10.1–10.5 were verified against the local 2nd-edition
PDF. Figs. 10.2/10.3 use the book's printed log y-axis (ticks 100/200/400/1000,
x to 500 episodes, averaged over 100 runs) and Fig. 10.4 uses the printed log
x-axis for α and 100-run averaging; these settings apply at `--scale book`,
which stages candidates for review. The reviewed candidates for 10.2–10.4 were
applied to the committed PNGs. Fig. 10.5 uses the printed 2M-step
access-control run at book scale (20k steps by default). Other episode counts
are not printed and stay illustrative.

- `figures/fig_10_1_cost_to_go.png` — cost-to-go at several episodes (Fig. 10.1)
- `figures/fig_10_2_mountain_car_alpha.png` — learning curves vs α (Fig. 10.2)
- `figures/fig_10_3_nstep_mountain_car.png` — n=1 vs n=8 (Fig. 10.3)
- `figures/fig_10_4_alpha_n_grid.png` — α × n early performance (Fig. 10.4)
- `figures/fig_10_5_access_control.png` — policy/value heatmaps (Fig. 10.5)
- `figures/example_10_2_mountain_car.png` — Mountain Car learning curve
  (illustrative; Sec. 10.1).
- `figures/example_10_1_access_control.png` — average reward per step vs time on
  access-control queuing (illustrative; Sec. 10.2/10.3, Example 10.2).

## Implementation Notes
- Mountain Car dynamics live in `rl_envs.mountain_car.MountainCarEnv` (book
  dynamics, Eq. in Sec. 10.1). Tile coding is imported from Chapter 9 (DRY).
- `mountain_car_features` produces the 512-feature sparse vector for
  (position, velocity) in 8 tilings.
- `run_mountain_car` uses epsilon-greedy exploration (ε = 0.1) — a purely greedy
  policy from zero weights never escapes the valley (see Exercise 10.5).
- Import as a package: `from chapter_10.solution import ...`.

## Quick Start
```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
python -m pytest notebooks/chapter_10/legacy_tests/ -v  # archived reference tests
python -m pytest
ruff check chapter_10/
python scripts/run_quality_gates.py 10
```

---

*Last updated: 2026-11-30*

## Source and license

This chapter is derived from or cites Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (MIT Press, 2018), licensed under CC BY-NC-ND 2.0. See [../license.md](../license.md) and [../credits.md](../credits.md). Repository code is original and released under the MIT License.
