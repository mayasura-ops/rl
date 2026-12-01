# Chapter 11 — Off-policy Methods with Approximation

> Reference implementation of Sutton & Barto's
> _Reinforcement Learning: An Introduction_ (2nd Edition), Chapter 11

## Overview
Off-policy prediction with function approximation: the deadly triad (function
approximation + bootstrapping + off-policy), the semi-gradient instability,
and gradient-corrected objectives (MSPBE) on an exactly-enumerable counterexample.

## Exercises and Solutions

- [exercises.md](exercises.md) — Exercises 11.1–11.5 derived from Sections
  11.1–11.4 with derivations and coding pointers (`SemiGradientOffPolicyAgent`,
  `behavior_stationary`, `projected_bellman_solution`, `mspbe`,
  `mspbe_gradient_descent`).

## Algorithms Implemented
- [x] Semi-gradient off-policy TD(0) with importance sampling (`SemiGradientOffPolicyAgent`) ✅
- [x] Baird-style asymmetric hub counterexample (MDP, exact eigen-solve) (`baird_*`) ✅
- [x] Behavior stationary distribution (exact) (`behavior_stationary`) ✅
- [x] Projected Bellman solution (exact linear solve) (`projected_bellman_solution`) ✅
- [x] MSPBE value and gradient descent (`mspbe`, `mspbe_gradient_descent`) ✅

## Book Reference
- Section 11.1/11.2: The deadly triad; semi-gradient methods off-policy
- Example 11.1: Baird's counterexample (implemented as an exactly-verifiable
  hub-star variant; verbatim book example not verifiable from the local PDF summary)
- Section 11.3: The projected Bellman equation
- Section 11.4: Gradient-correction methods / MSPBE

## Not implemented (with justification)
- **TDC/GTD recursions verbatim** — descoped. The notebooks implement the
  repository's *illustrative expected-update* `tdc` variant and the exact MSPBE
  gradient (the objective those methods minimize), both labelled as such;
  half-remembered verbatim recursions would violate this repo's
  "never fabricated" fidelity rule.
- **Emphatic TD (ETD) recursion verbatim** — descoped; Exercise 11.5 documents
  the theory and `off_policy_approximation.ipynb` shows the repository's
  simplified one-step emphatic expected-update variant as an illustration,
  not as a verified book algorithm.
- **Nonlinear (neural network) counterexample** — descoped with Chapter 9's
  justification.

## Notebooks (authoritative learning artifacts)

- [`../notebooks/environments/baird.ipynb`](../notebooks/environments/baird.ipynb)
  — inline Baird star, behavior/target distributions, projection matrices and
  the exact projected-Bellman solution; one sampled transition. No book figure.
- [`../notebooks/chapter_11/off_policy_approximation.ipynb`](../notebooks/chapter_11/off_policy_approximation.ipynb)
  — Algorithm 11.1, Example 11.1, MSPBE/gradient descent, TDC and emphatic-TD
  variants with verbatim pseudocode plus explanations; owns **Sutton & Barto
  (2nd ed.), Fig. 11.2 / 11.6 / 11.7** and the illustrative divergence/MSPBE
  charts.
- [`../notebooks/chapter_11/comparison.ipynb`](../notebooks/chapter_11/comparison.ipynb)
  — semi-gradient off-policy TD vs TDC vs emphatic TD and expected-vs-sampled
  updates; all charts labelled "Illustrative (not a book figure)".
- `../notebooks/chapter_11/legacy_tests/` — archived `chapter_11/tests/`
  (reference only; root `tests/` unchanged).

Every notebook is a self-contained inline copy (no imports from `chapter_11`
or `rl_envs`), uses the central `SEED / RUNS / STEPS / SCALE` seed block, and
renders its charts inline with no PNG files and no config changes. There is
deliberately no standalone `figures.ipynb`. **The Baird figures in this
repository use expected (full-distribution) updates, not sampled transitions**,
so they stay illustrative; the `.py` files remain for the root test suite and
may drift.

## Figures

Regenerate with `python chapter_11/figures/generate_figures.py`. Figure
numbers 11.2/11.6/11.7 were verified against the local 2nd-edition PDF.
The Baird-star panels use expected (full-distribution) updates, not sampled
transitions, so they are labelled illustrative reproductions.

- `figures/fig_11_2_baird_divergence.png` — semi-gradient divergence (Fig. 11.2)
- `figures/fig_11_6_tdc_baird.png` — TDC on Baird's star (Fig. 11.6)
- `figures/fig_11_7_emphatic_td_baird.png` — one-step emphatic TD (Fig. 11.7)
- `figures/example_11_1_divergence.png` — semi-gradient off-policy TD, ||w|| on log scale,
  diverging (illustrative demonstration).
- `figures/example_11_2_mspbe.png` — MSPBE gradient descent: monotone (conditioning-limited)
  decrease of MSPBE and ||w|| (illustrative demonstration).

## Implementation Notes
- The hub star is intentionally asymmetric under action B (outer → outer_1) so the
  behavior distribution concentrates off-center and the expected semi-gradient map
  is indefinite; this is computed exactly (lstsq eigen-solve), not sampled.
- All functions operate on NumPy arrays; import as a package:
  `from chapter_11.solution import ...`.
- Exact book figure numbers are now verified against the local PDF; all plots
  are illustrative reduced-scale reproductions, not pixel-level copies.

## Quick Start
```bash
# Notebooks are the authoritative artifacts; legacy tests are archived.
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # refresh committed notebook outputs
python scripts/figure_scale.py --audit
python -m pytest notebooks/chapter_11/legacy_tests/ -v
python -m pytest tests/ -q
ruff check chapter_11/
python scripts/run_quality_gates.py 11
```

---

*Last updated: 2026-11-18*

## Source and license

This chapter is derived from or cites Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (MIT Press, 2018), licensed under CC BY-NC-ND 2.0. See [../license.md](../license.md) and [../credits.md](../credits.md). Repository code is original and released under the MIT License.
