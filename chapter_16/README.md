# Chapter 16 — Applications and Case Studies

> Reference implementation of Sutton & Barto's
> _Reinforcement Learning: An Introduction_ (2nd Edition), Chapter 16

## Overview
The book's Chapter 16 is a survey: TD-Gammon (16.1), Samuel's checkers player
(16.2), Watson's Daily-Double wagering (16.3), memory controller optimization
(16.4), deep RL for video games (16.5), AlphaGo/AlphaGo Zero (16.6),
personalized web services (16.7) and thermal soaring (16.8). It contains no
boxed algorithms, and the applications described are far too large to
reproduce here.

## Notebooks (authoritative teaching artifacts)

The self-contained Jupyter notebooks are the source of truth for how this
chapter's applications are taught; the `*.py` files remain for the root test
suite and may drift. Every notebook is self-contained (no imports from
`chapter_16` or `rl_envs`), uses the `python3` kernel with a central
`SEED / RUNS / STEPS / SCALE` block, and renders its charts inline. There is
deliberately **no standalone `figures.ipynb`** and no new PNG is written.

| Notebook | Contents |
| --- | --- |
| [`notebooks/environments/applications.ipynb`](../notebooks/environments/applications.ipynb) | Inline `InventoryEnv` (order-up-to, Poisson demand, holding/backlog costs), `QueueEnv` (Poisson arrivals, two service probabilities and costs) and Tic Tac Toe state/action helpers; one seeded transition per task and the inline `fig_16_applications_demo` overview. Owns **no book figure**. |
| [`notebooks/chapter_16/applications.ipynb`](../notebooks/chapter_16/applications.ipynb) | Algorithms 16.1 (`sarsa_inventory`, greedy baseline) and 16.2 (`q_learning_queue`, `bellman_target`), each preceded by its verbatim numbered pseudocode and a plain-language explanation; Exercise 16.1 TD-Gammon-*like* linear-value self-play with **Sutton & Barto (2nd ed.), Fig. 16.1** rendered inline under the exercise; Exercise 16.2 UCT/MCTS on Tic Tac Toe. Also owns one illustrative inventory-cost trace and one queue waiting-time trace. |
| [`notebooks/chapter_16/comparison.ipynb`](../notebooks/chapter_16/comparison.ipynb) | Comparisons only: learned vs greedy inventory policy, queue service-speed sweep, UCT/MCTS vs random play. Every chart is labelled "Illustrative (not a book figure)"; **no book figure is owned here**. |
| [`notebooks/chapter_16/legacy_tests/`](../notebooks/chapter_16/legacy_tests/) | The archived `chapter_16/tests/` suite (reference only). The root `tests/` suite is unchanged. |

**Seeded results and scope caveats.** All numerical summaries in these
notebooks are **seeded demonstrations on this machine, not universal
results**; the book prints no seed, episode budget or service distribution
for its survey. Fig. 16.1 is rendered only in the *TD-Gammon-like* sense: the
printed figure is an external network schematic and the inline curve is an
illustrative redraw of this repository's simplified
`fig_16_1_td_gammon_learning.png`. Full TD-Gammon, checkers, Watson wagering,
memory control, Atari/Go, web services and thermal soaring stay in the
explicit [Scope](#scope) list below. Every chart is inline, labelled either
with its book-figure caveat or "Illustrative (not a book figure)". No PNG
files, `config/figure_settings.json` entries or `scripts/figure_scale.py`
changes are introduced, so `python scripts/figure_scale.py --audit` still
covers only committed `chapter_*/figures/` PNGs.

## Exercises and Solutions

- [exercises.md](exercises.md) — derived exercises from the applied-RL/control case studies (§16.1–16.8
  survey + Chapter 4 DP methodology as it underlies the applied formulations), labeled [derived], with
  book §/PDF-page citations and coding-exercise pointers into this chapter (`InventoryEnv`,
  `sarsa_inventory`, `QueueEnv`, `q_learning_queue`).

This chapter therefore implements two **small classic control applications**
in the same spirit — sequential decision problems deployed against a real
cost model, solved with the tabular methods of Chapters 6–7:

1. **Algorithm 16.1** — multi-period **inventory management** with Sarsa
   (order-up-to action, Poisson demand, order/holding/stockout costs),
2. **Algorithm 16.2** — a **single-server queue** MDP with an
   expedited-service decision, waiting-time costs, and Q-learning.

## Algorithms Implemented
- [x] algorithm_16.1 — Inventory management controlled with Sarsa
  (`InventoryEnv`, `sarsa_inventory`, `evaluate_inventory_policy`,
  `greedy_inventory_action`)
- [x] algorithm_16.2 — Simplified resource-control application: single-server
  queue scheduling with a service-speed action (`QueueEnv`,
  `q_learning_queue`, `evaluate_queue_policy`, `greedy_queue_action`,
  `bellman_target`)
- [x] exercise_16.1 — TD-Gammon-like self-play with a linear value function on
  the PipRace backgammon approximation (`PipRaceEnv`, `TDGammonAgent`,
  `train_td_gammon`, `evaluate_match`, `plot_td_gammon_learning`; shared
  environment/agent code lives in `rl_envs.pip_race`)
- [x] exercise_16.2 — Monte Carlo Tree Search with UCT selection on Tic Tac Toe
  (`TicTacToe`, `MCTSPlayer`, `uct_score`, `random_rollout`; shared code lives
  in `rl_envs.tictactoe`)

## Book Reference
- Section 16.1–16.8: applications surveyed (no executable pseudocode — this
  chapter's implementations are independent small MDPs, not book algorithms)
- Section 6.4 (Sarsa), Section 6.2 (TD(0) error), Section 6.5 (Q-learning):
  the learning algorithms used
- Section 3.x (finite-horizon episodic tasks): time-limit truncation is a
  truncation, not termination — handled by bootstrapping, see `bellman_target`

## What Is Modeled vs. What Is Optimized
Both implementations are genuine sequential **decision problems with a cost
model**: the agent picks order quantities / service effort to minimize
long-run cost. There is no application-domain fidelity claim beyond these
cost models; they are synthetic-but-honest sandbox MDPs standing in for the
class of problems in the chapter (operations research-style control with
stochastic demand/arrivals).

## Implementation Notes / Simplifications
- **Common simplifications**: tabular state (inventory level; customers in
  system), Poisson demand/arrivals, fixed period cost models, finite-horizon
  episodes (12 periods / 40 periods), constant-α updates, ε-greedy behavior,
  undiscounted true problem treated with γ = 0.95 in training.
- **Truncated episodes**: the time limit is a truncation, not a terminal
  state. Targets bootstrap at truncation (`bellman_target(terminal=False)`);
  treating it as terminal biases early-period values toward pure immediate
  cost. The queue Q-learning target is constructed through the explicit
  `bellman_target` helper, which is also unit-tested for both branches.
- **Order-up-to action**: action a means "raise position to a"; choosing
  a ≤ current inventory orders nothing (equivalent to not ordering).
- **Learned queue policy**: with the default waiting cost h = 2.0, waiting
  dominates the service-cost premium, and the learned policy essentially
  always expedites — this is the near-optimal behaviour for these
  parameters, verified by evaluation against an all-expedited reference.
  The tests only assert improvement vs. random and vs. never-expediting.
- **Evaluation protocol**: environment parameters are explicit; evaluation
  uses a disjoint seeded demand/arrival stream (`episodes=200–300`), so all
  compared policies face identical scenario sequences.

## Results (seeded, this machine)
- Inventory (seed 0, 600 training episodes): learned ≈ 6.6 cost/period vs.
  zero-order ≈ 13.4 and random ≈ 7.4 (200 eval episodes).
- Queue (seed 0, 1500 training episodes): learned ≈ 8.0 cost/period vs.
  random ≈ 9.3 and never-expediting ≈ 11.0 (300 eval episodes).

## Scope
- Not implemented: TD-Gammon, checkers, Watson wagering, memory control,
  Atari/Go deep RL, web services, thermal soaring — none have executable
  specifications in the book and all are research-scale.

## How to Run

**Notebook Quick Start** (from the repository root; on Windows use `python`,
there is no `python3` shell alias):

```bash
bash scripts/run_notebooks.sh                          # non-destructive smoke run
bash scripts/run_notebooks.sh --inplace                # refresh committed outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

The smoke script re-executes **every** notebook, so back up other chapters'
committed outputs before using `--inplace`. All stochastic cells use the
notebooks' central `SEED / RUNS / STEPS / SCALE` block; reported numbers are
seeded demonstrations, not universal results.

**Reference Python suite** (the chapter's tests were archived by `git mv`):

```bash
python -m pytest notebooks/chapter_16/legacy_tests/ -v
python -m pytest chapter_16 -q
.venv\Scripts\ruff.exe check chapter_16 --select E,F,N,W
```

---
*Last updated: 2026-11-30*

## Source and license

This chapter is derived from or cites Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (MIT Press, 2018), licensed under CC BY-NC-ND 2.0. See [../license.md](../license.md) and [../credits.md](../credits.md). Repository code is original and released under the MIT License.
