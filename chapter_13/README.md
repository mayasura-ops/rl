# Chapter 13 — Policy Gradient Methods

> Reference implementation of Sutton & Barto's
> _Reinforcement Learning: An Introduction_ (2nd Edition), Chapter 13

## Overview
Policy gradient methods: learn a parameterized policy pi(a|s, theta) directly
rather than deriving it from a value function. This chapter implements the
policy gradient theorem (numeric check), REINFORCE, REINFORCE with baseline,
one-step actor-critic, the average-reward (continuing) variant, and a Gaussian
policy for continuous actions.

## Notebooks (authoritative learning artifacts)

The Jupyter notebooks under `notebooks/` are now the primary teaching artifacts
for this chapter; the `chapter_13/*.py` files remain for the root pytest suite
and are allowed to drift. Every notebook is a self-contained inline copy (no
imports from `chapter_13` or `rl_envs`), uses the `python3` kernel, and carries a
central `SEED / RUNS / STEPS / SCALE` block. There is deliberately **no
standalone `figures.ipynb`**.

- [`notebooks/environments/policy_gradient_envs.ipynb`](../notebooks/environments/policy_gradient_envs.ipynb)
  — inline `PolicyEnvironment`, three-state `ShortCorridorEnv` and
  `GaussianPolicy`; one seeded episode per task and the
  `example_13_1_policy_gradient_demo` rendered inline. No numbered book figure.
- [`notebooks/chapter_13/policy_gradient.ipynb`](../notebooks/chapter_13/policy_gradient.ipynb)
  — Book Steps 13.2–13.7 (theorem check, REINFORCE, REINFORCE with baseline,
  one-step actor-critic, continuing actor-critic, Gaussian policies). Each
  pseudocode block has its verbatim numbered steps and a plain-language
  explanation before the implementation; includes an illustrative softmax
  probability-evolution chart.
- [`notebooks/chapter_13/short_corridor.ipynb`](../notebooks/chapter_13/short_corridor.ipynb)
  — Example 13.1: closed-form value and gradient, exact value ascent,
  `ShortCorridorREINFORCE` and Monte-Carlo cross-checks. Owns inline **Figs.
  13.1 and 13.2** plus an illustrative episode-return trace.
- [`notebooks/chapter_13/comparison.ipynb`](../notebooks/chapter_13/comparison.ipynb)
  — seeded REINFORCE / REINFORCE-with-baseline / actor-critic mean return and
  variance on the same task, plus a Gaussian log-probability visualization.
  Every chart is labelled "Illustrative (not a book figure)".
- `notebooks/chapter_13/legacy_tests/` — the archived `chapter_13/tests/` suite
  (reference only). The root `tests/` suite is unchanged.

**Figure and chart map.**

| Chart | Notebook |
| --- | --- |
| **Sutton & Barto (2nd ed.), Fig. 13.1** (corridor value) | [`short_corridor.ipynb`](../notebooks/chapter_13/short_corridor.ipynb) |
| **Sutton & Barto (2nd ed.), Fig. 13.2** (REINFORCE on the corridor) | [`short_corridor.ipynb`](../notebooks/chapter_13/short_corridor.ipynb) |
| Softmax evolution, three-algorithm comparison, Gaussian log-probability | `policy_gradient.ipynb`, `comparison.ipynb` (all illustrative) |

**Caveats.** The short-corridor figure identities cannot be verified against
the local 2nd-edition PDF summary, so Figs. 13.1/13.2 are illustrative
reproductions, not pixel-level copies. REINFORCE is high-variance: the notebooks
average a small number of seeded runs and use reduced episode counts, stated
under every chart. The continuing actor-critic uses the correct differential
update with γ = 1 but is demonstrated on truncated episodic streams; this
deviation from the book's continuing setting is stated explicitly. All charts
are rendered inline: no PNG files, no `config/figure_settings.json` entries and
no `scripts/figure_scale.py` changes.

## Exercises and Solutions

- [exercises.md](exercises.md) — Exercises 13.1–13.3 with from-scratch solutions (derivation of p* = 2 − √2 ≈ 0.586 for Example 13.1), book §/equation/PDF-page citations, and coding-exercise pointers into this chapter (`PolicyGradientAlgorithm`, `PolicyGradientWithBaseline`, `ActorCriticAlgorithm`, `GaussianPolicy`, `ShortCorridorEnv`).
- Figures: `figures/fig_13_1_short_corridor_value.png` (closed-form V1(p) curve + MC cross-checks, p* marker),
  `figures/fig_13_2_reinforce_short_corridor.png` (REINFORCE learning curve + exact value-ascent).
  See `figures/generate_figures.py` to regenerate.

## Algorithms Implemented
- [x] algorithm_13.1 — Policy gradient theorem: numeric verification (`check_policy_gradient_theorem`) ✅
- [x] algorithm_13.2 — REINFORCE: Monte Carlo policy gradient (`PolicyGradientAlgorithm`) ✅
- [x] algorithm_13.3 — REINFORCE with (learned state-value) baseline (`PolicyGradientWithBaseline`) ✅
- [x] algorithm_13.4 — Actor-critic methods, one-step episodic (`ActorCriticAlgorithm`, `ActorCriticAgent`) ✅
- [x] algorithm_13.5 — Policy gradient for continuing problems (`ContinuingActorCritic`, average-reward delta) ✅
- [x] algorithm_13.6 — Policy parameterization for continuous actions (`GaussianPolicy`, tabular mean + learnable log-sigma) ✅
- [x] Example 13.1 — Short corridor MDP (`ShortCorridorEnv`, `ShortCorridorREINFORCE`,
  `run_short_corridor_reinforce`, `run_short_corridor_value_ascent`) with closed-form
  V1(p) = 2(p-2)/(p(1-p)) maximized at p* = 2 - √2 ≈ 0.586; REINFORCE and exact
  value-ascent, plus Monte-Carlo cross-checks. Illustrative demonstration; figure
  identities cannot be verified against the local PDF summary. ✅

## Book Reference
- Section 13.2: The Policy Gradient Theorem (episodic and continuing forms)
- Section 13.3: REINFORCE: Monte Carlo Policy Gradient
- Section 13.4: REINFORCE with Baseline
- Section 13.5: Actor-Critic Methods
- Section 13.6: Policy Gradient for Continuing Problems
- Section 13.7: Policy Parameterization for Continuous Actions
- Section 13.1: Policy Approximation and its Advantages (Example 13.1 — short corridor)

## Implementation Notes
- Policies are tabular softmax over action preferences (the book's running
  formulation); test-compatible sklearn-style `fit`/`predict` interface with
  `learning_rate`/`gamma` attributes.
- `run_policy_gradient_simulation(algorithm, env, ...)` trains on a bandit
  `PolicyEnvironment` and returns per-episode total rewards.
- `main(seed=...)` runs a REINFORCE-with-baseline demo.
- **Example 13.1 (short corridor):** `ShortCorridorEnv` implements the 3-state
  switched-action MDP; episodes are capped by `max_steps` (5000) to bound the
  self-loop at state 1. `short_corridor_value_gradient` gives the analytic
  dV1/dp (numerically stable from p in (0,1)); `run_short_corridor_value_ascent`
  converges deterministically to p*, while `run_short_corridor_reinforce`
  demonstrates empirical REINFORCE (high-variance with all-negative rewards).
  Figures 13.1 (short-corridor value) and 13.2 (REINFORCE on the corridor) are
  reduced-scale illustrative reproductions whose exact identities cannot be
  verified against the local 2nd-edition PDF summary; they are not pixel-level
  copies. The inline notebook versions are authoritative.
- Import as a package (`from chapter_13.solution import ...`); see
  `chapter_13/__init__.py` for the package marker.

## Quick Start
```bash
# Authoritative notebooks: non-destructive smoke, then seed-reproducible render
bash scripts/run_notebooks.sh
bash scripts/run_notebooks.sh --inplace   # re-executes EVERY notebook; back up others first
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
python -m pytest notebooks/chapter_13/legacy_tests/ -v   # archived reference tests
ruff check chapter_13/
python scripts/run_quality_gates.py 13
```

On this Windows host use `python` (there is no `python3` shell alias); the
notebook kernel spec remains `python3`. Every stochastic cell reads the central
`SEED / RUNS / STEPS / SCALE` block, so **Restart & Run All** reproduces the
committed outputs.""

---

*Last updated: 2026-11-12*

## Source and license

This chapter is derived from or cites Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (MIT Press, 2018), licensed under CC BY-NC-ND 2.0. See [../license.md](../license.md) and [../credits.md](../credits.md). Repository code is original and released under the MIT License.
