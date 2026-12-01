# Chapter 1 — What is Reinforcement Learning?

This chapter introduces the reinforcement learning problem through the **Gridworld** example from Sutton & Barto, Section 1.3.

## Quick Start (notebooks)

The self-contained notebooks are the authoritative learning artifacts for this
chapter. From the repository root:

```bash
bash scripts/run_notebooks.sh           # non-destructive smoke check
bash scripts/run_notebooks.sh --inplace # intentionally refresh committed outputs
```

Requires `numpy`, `matplotlib`, `jupyter`, `nbconvert` and `ipykernel`; the script
invokes `python -m nbconvert` and stops at the first execution error. Restart &
Run All on any notebook reproduces its committed outputs from its central
`SEED` / `RUNS` / `STEPS` / `SCALE` block.

## Contents

| File | Description |
|------|-------------|
| `notebooks/environments/gridworld.ipynb` | Authoritative §1.3 environment, seeded episode and inline Fig. 1.2 schematic |
| `notebooks/chapter_01/introduction.ipynb` | Concepts, Exercises 1.1–1.5, pseudocode walkthroughs and two illustrative charts |
| `notebooks/chapter_01/comparison.ipynb` | Seeded random-vs-hand-coded return comparison and γ sweep |
| `pseudocode.py` | Historical pseudocode mapping to the book's Gridworld MDP steps (kept for the test suite) |
| `exercise_1_1.py` | Historical Gridworld environment and agent simulation (kept for the test suite) |
| `notebooks/chapter_01/legacy_tests/` | Archived `chapter_01/tests/` suite (moved with `git mv`, reference only) |

The `.py` files remain for the root test suite and may drift from the notebooks;
nothing is imported from `chapter_01` or `rl_envs` inside a notebook. Run
`python -m pytest tests/ -q` from the repository root for the active suite.

## Exercises and Solutions

- [exercises.md](exercises.md) — Exercises 1.1–1.5 with from-scratch solutions, book §/PDF-page
  citations, and coding-exercise pointers into this chapter (GridWorld, agents, episode runs).

## The Gridworld MDP (Figure 1.2)

A 4x4 grid world with terminal states A and B:

- **State A**: Best action → reward +10 (A+), second best → state transition to B (reward +5)
- **State B**: Actions lead to C (up, right) or D (down, left), all reward +5
- **Terminal states**: A+ and D (absorbing states)

### Embedded charts

- `notebooks/environments/gridworld.ipynb` — **Sutton & Barto (2nd ed.), Fig. 1.2**:
  an inline gridworld *diagram/schematic* with states, actions and rewards (the
  book prints no data for this figure).
- `notebooks/chapter_01/introduction.ipynb` — "Illustrative (not a book figure)":
  a seeded episode trace (states visited and cumulative reward) and discounted
  return vs γ for one fixed trajectory.
- `notebooks/chapter_01/comparison.ipynb` — "Illustrative (not a book figure)":
  random vs hand-coded mean return and a γ sweep.

A chart illustrating one environment lives inline in that section; comparisons
and parameter sweeps live in `comparison.ipynb`. Charts are rendered inline in
committed notebook outputs: no PNG files, no `config/` entries and no changes to
`scripts/figure_scale.py`. There is no standalone `figures.ipynb`.

### Key Concepts Introduced
1. **Agent** — The learner and decision maker
2. **Environment** — Everything the agent interacts with
3. **State (s)** — Current situation
4. **Action (a)** — What the agent can do
5. **Reward (r)** — Numeric feedback signal
6. **Return (G_t)** — Discounted sum of future rewards

---

*Last updated: 2026-10-13*

## Source and license

This chapter is derived from or cites Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (MIT Press, 2018), licensed under CC BY-NC-ND 2.0. See [../license.md](../license.md) and [../credits.md](../credits.md). Repository code is original and released under the MIT License.
