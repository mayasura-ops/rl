# Chapter 2 — Bandits

> Reference implementation of Sutton & Barto's
> _Reinforcement Learning: An Introduction_ (2nd Edition)

## Overview
This chapter covers multi-armed bandits and the exploration strategies the
literature developed for them (optimistic initial values, upper-confidence-bound
action selection, descending optimism bonus), plus their application to
tabular Q-learning on small MDPs.

## Exercises and Solutions

- [exercises.md](exercises.md) — Exercises 2.1–2.9 with from-scratch solutions, book §/equation/PDF-page citations, and coding-exercise pointers into this chapter (`BanditProblem`, `ActionValueEstimator`, `select_epsilon_greedy`, `ucb_bonus`, `select_ucb`, `GradientBanditAgent`, `ContextualBandit`), followed by derived exploration exercises from book §§2.6–2.7.

## Algorithms Implemented
- [x] algorithm_2.1 — k-armed bandit problem (`BanditProblem`)
- [x] algorithm_2.2 — action-value estimation / sample averages (`ActionValueEstimator`)
- [x] algorithm_2.3 — epsilon-greedy (`select_epsilon_greedy`)
- [x] algorithm_2.4 — UCB (`ucb_bonus`, `select_ucb`)
- [x] algorithm_2.5 — gradient bandit (`GradientBanditAgent`, `select_softmax`)
- [x] exercise_2.3 — non-stationary bandits (`simulate_nonstationary`)
- [x] exercise_2.4 — optimistic initial values (`simulate_optimistic_initial_values`)
- [x] exercise_2.5 — UCB with uncertainty (`simulate_ucb_uncertainty`)
- [x] exercise_2.6 — contextual bandits (`ContextualBandit`)
- [x] exploration — UCB (`run_ucb_bandit`, `q_learning_ucb`), optimism in the face of
  uncertainty (`run_optimistic_greedy_bandit`, `q_learning_optimistic`, descending bonus
  (`run_descending_bonus_bandit`, `q_learning_descending_bonus`), small MDP
  (`make_small_gridworld`)

## Figures

- `figures/fig_2_6_parameter_study.png` — book Fig. 2.6 parameter study:
  average reward over the first 1000 steps for ε-greedy, UCB, gradient bandit
  and greedy with optimistic initialization. Implemented by
  `run_parameter_study` / `plot_figure_2_6` and registered as
  `ch02.fig_2_6_parameter_study` in `config/figure_settings.json`. The book
  prints the parameter grids and averaging window; the number of independent
  runs is a repository setting (quick=200, book=2000). Regenerate with
  `python chapter_02/figures/generate_figures.py`. Figs. 2.1–2.5 remain legacy
  committed assets.

## Book Reference
- Section 2.2: The k-armed bandit problem; Section 2.3: Action values and sample averages / ε-greedy;
  Section 2.4: Incremental implementation / non-stationary step sizes; Section 2.5: Tracking a
  non-stationary problem; Section 2.6: Optimistic initial values; Section 2.7: Upper-confidence-bound
  action selection; Section 2.8: Gradient bandit algorithms; Section 2.9: Associative search /
  contextual bandits.
- Exploration implementations reference book Section 2.7 (UCB, Eq. 2.8), Section 2.6 (optimistic
  initial values, Fig. 2.3), and Exercise 11.1 (descending optimism bonus / OFU).

## Environment Setup
All bandit algorithms in this chapter use only `numpy`; the Q-learning exploration runs use the
shared `FiniteMDP` from `chapter_03`.

## Notebooks (authoritative)

The chapter's learning artifacts are now self-contained Jupyter notebooks under
`../notebooks/`:

- [`../notebooks/environments/bandit_testbed.ipynb`](../notebooks/environments/bandit_testbed.ipynb)
  — k-armed testbed (`BanditProblem`) with **Fig. 2.1** inline.
- [`../notebooks/chapter_02/bandits.ipynb`](../notebooks/chapter_02/bandits.ipynb)
  — algorithms and inline implementations, with **Fig. 2.2** (ε-greedy),
  **Fig. 2.3** (optimistic initial values) and **Fig. 2.5** (gradient bandit)
  created in their respective sections. Fig. 2.1 stays in the environment
  notebook; UCB's comparison chart lives in `comparison.ipynb`.
- [`../notebooks/chapter_02/comparison.ipynb`](../notebooks/chapter_02/comparison.ipynb)
  — **Fig. 2.4** (UCB vs ε-greedy) and **Fig. 2.6** (parameter study over
  ε, c, α and Q₀).

Beyond the numbered figures, the notebooks include illustrative execution charts
(non-stationary drift, contextual-bandit learning, gridworld Q-learning progress,
and an exploration-rule comparison), each explicitly labelled as not a book
figure. The numbered pseudocode from `pseudocode.py` appears in markdown cells,
and every inline docstring explains its parameters locally.

Notebooks are inline copies, not importers of `solution.py`; the `.py` files are
kept for the root test suite and may drift. The former `chapter_02/tests/` suite
was archived at `../notebooks/chapter_02/legacy_tests/` and is no longer the
primary check.

## Quick Start
```bash
# Execute every notebook (non-destructive smoke check, from repo root)
bash scripts/run_notebooks.sh

# To refresh the committed, rendered notebook outputs instead
bash scripts/run_notebooks.sh --inplace

# Root test suite (the chapter's old tests were archived)
python -m pytest tests/ -v

# Lint
ruff check chapter_02/
```

## Source and license

This chapter is derived from or cites Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (MIT Press, 2018), licensed under CC BY-NC-ND 2.0. See [../license.md](../license.md) and [../credits.md](../credits.md). Repository code is original and released under the MIT License.
