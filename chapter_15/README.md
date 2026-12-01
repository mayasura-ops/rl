# Chapter 15 — Neuroscience

> Reference implementation of Sutton & Barto's
> _Reinforcement Learning: An Introduction_ (2nd Edition), Chapter 15 (Neuroscience)

## Overview
Chapter 15 relates reinforcement learning to the neuroscience of reward
processing. The core implementable content is the **reward prediction error
hypothesis of dopamine neuron activity** (Sections 15.3 and 15.6): the phasic
activity of dopamine neurons tracks the TD error δ. This chapter simulates
the idealized conditioning task of Section 15.6 with a TD(λ) learner over a
complete serial compound (CSC) layout and reads δ as a phasic dopamine
response.

## Notebooks (authoritative teaching artifacts)

The self-contained Jupyter notebooks are the source of truth for how this
chapter's models are taught; the `*.py` files remain for the root test suite
and may drift. Every notebook is self-contained (no imports from `chapter_15`
or `rl_envs`), uses the `python3` kernel with a central
`SEED / RUNS / STEPS / SCALE` block, and renders its charts inline. There is
deliberately **no standalone `figures.ipynb`** and no new PNG is written.

| Notebook | Contents |
| --- | --- |
| [`notebooks/environments/dopamine.ipynb`](../notebooks/environments/dopamine.ipynb) | Inline cue/reward trial sequence, ITI/CSC model state, `reward_indicators`, `cue_reward_trial`, `_run_and_summarize_trial` and `simulate_conditioning`; one seeded trial with its reward prediction error. Owns **no book figure**. |
| [`notebooks/chapter_15/dopamine_models.ipynb`](../notebooks/chapter_15/dopamine_models.ipynb) | Algorithms 15.1 (`PhasicDopamineModel`, TD-error Eqs. 14.4–14.6) and 15.2 (`simulate_conditioning_trace`), each preceded by verbatim numbered pseudocode and a plain-language explanation. Renders the simplified **Sutton & Barto (2nd ed.), Fig. 15.5** inline under the model, with biological-simplification caveats, plus an illustrative δ(t) heatmap, reward-time raster and conditioning trace. |
| [`notebooks/chapter_15/comparison.ipynb`](../notebooks/chapter_15/comparison.ipynb) | Condition comparisons only: TD-error traces for rewarded vs omitted-reward trials and for early vs late training. Every chart is labelled "Illustrative (not a book figure)"; **no book figure is owned here**. |
| [`notebooks/chapter_15/legacy_tests/`](../notebooks/chapter_15/legacy_tests/) | The archived `chapter_15/tests/` suite (reference only). The root `tests/` suite is unchanged. |

**Model vs algorithm scope.** These notebooks implement a *computational
model of a neural signal*: δ is literally the TD error, and the
prediction-error hypothesis of Section 15.3 is that phasic dopamine activity
corresponds to it. No biological fidelity is claimed — no spikes, anatomy,
receptor pathways or measured data are simulated. Topics without an
executable book algorithm (actor–critic schematics, addiction, D1/D2
pathways, collective RL, model-based accounts, microstimuli) are **not**
invented here; see [Scope](#scope) below.

**Chart placement rule.** A single-model chart sits beside its algorithm; a
comparison across reward conditions or training stages lives in
`comparison.ipynb`. Every chart is rendered inline, labelled either with its
book figure and caveats or "Illustrative (not a book figure)". No PNG files,
`config/figure_settings.json` entries or `scripts/figure_scale.py` changes
are introduced, so `python scripts/figure_scale.py --audit` still covers only
committed `chapter_*/figures/` PNGs.

## Exercises and Solutions

- [exercises.md](exercises.md) — derived exercises from the book's Chapter 15 (neuroscience of learning;
  §15.3–15.6 RPE/TD correspondence, §15.7–15.8 actor-critic, §15.12 addiction), labeled [derived], with
  book §/PDF-page citations and coding-exercise pointers into this chapter (`PhasicDopamineModel`,
  `simulate_conditioning_trace`).

The chapter also discusses dopamine anatomy, D1/D2 receptor pathways,
habit-vs-goal-directed control, drug addiction models, collective RL, and
model-based vs. model-free distinctions — none of which come with executable
algorithms, so they are out of scope (see Scope).

## Algorithms Implemented
- [x] algorithm_15.1 — Phasic dopamine / TD-error model (`PhasicDopamineModel`,
  `simulate_conditioning`) — Sections 15.3, 15.6; Eqs. 14.4–14.6 (tabular)
- [x] algorithm_15.2 — Cue-reward conditioning trace (`simulate_conditioning_trace`) —
  Sections 15.5–15.6; acquisition/extinction/reinsertion of the phasic response

## Book Reference
- Section 15.3: The reward prediction error hypothesis of dopamine neuron activity
- Section 15.5: Experimental support (Romo & Schultz 1990; Ljungberg et al. 1992;
  Schultz et al. 1993; Schultz, Dayan & Montague 1997)
- Section 15.6: The TD error/dopamine correspondence; Figure 15.5 (the
  idealized task simulated here); Montague, Dayan & Sejnowski (1996)
- Figure 15.3/15.4: dopamine responses shift to earliest predictor; dip below
  baseline at omitted reward — both reproduced by the simulation
- Section 14.2.3 / Figure 14.2 (CSC representation): used as the state layout

## What Is a Model vs. an Algorithm
These are **computational models of a neural signal**, not algorithms. δ is
literally the TD error; the hypothesis (Sections 15.3/15.6) is that phasic
dopamine activity *is* δ (Montague et al. 1996). Nothing optimizes a
behavioural objective. The ITI state is frozen at 0 following the book's
episodic assumption ("predictions are confined to individual trials",
Section 15.6); the book's observation that ITI responses can emerge with
overtraining is therefore out of scope, not a bug.

## Implementation Notes / Simplifications
- **CSC layout, tabular TD(λ)**: one state per time step (complete serial
  compound, Figure 14.2 left), eligibility traces λ = 0.95 (book default),
  γ = 1.0 (book assumes ~1), α = 0.1, one shared ITI state with value/trace
  frozen at 0.
- **Backward-view update**: δ propagates through eligibility traces (Eqs.
  14.4–14.6), the tabular special case of semi-gradient TD(λ) (Chapter 12).
  With TD(0) alone (λ = 0) the cue shift is far slower (reward spreads back
  one state per trial), which is why the tests use λ = 0.95.
- **A negative δ is read as a dip below a neuron's background firing rate**,
  following Montague et al.'s assumption that dopamine activity corresponds
  to δ + b (b = background rate); only δ is simulated.
- **Extinction** is implemented as CS trials with the US omitted (reward 0),
  matching the "predicted reward omitted" condition of Figure 15.5.
- **Pattern verified** (see tests): early trials — large δ at the US and
  ~0 at the CS; late trials — δ at the CS and ~0 at the US; omission after
  learning — δ ≈ −R* at the expected US time; extinction fades the CS δ;
  reinsertion restores positive δ at the US.
- Deterministic simulation (no RNG needed); `seed`-like jitter is not used.

## Scope
- Not implemented (no executable algorithm in the book): actor–critic /
  dopamine pathway details (Section 15.7), ventral/dorsal striatum
  distinctions, D1/D2 receptor models, drug addiction simulations
  (Section 15.8), collective RL (Section 15.9), model-based dopamine
  accounts (Daw et al. 2006; Section 15.6 note), microstimulus (MS)
  representations (Ludvig et al. 2008).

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
notebooks' central `SEED / RUNS / STEPS / SCALE` block for deterministic,
small (20 states, 40–50 trials) runs.

**Reference Python suite** (the chapter's tests were archived by `git mv`):

```bash
python -m pytest notebooks/chapter_15/legacy_tests/ -v
python -m pytest chapter_15 -q
.venv\Scripts\ruff.exe check chapter_15 --select E,F,N,W
```

---
*Last updated: 2026-11-30*

## Source and license

This chapter is derived from or cites Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (MIT Press, 2018), licensed under CC BY-NC-ND 2.0. See [../license.md](../license.md) and [../credits.md](../credits.md). Repository code is original and released under the MIT License.
