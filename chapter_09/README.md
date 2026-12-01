# Chapter 9 — On-policy Prediction with Approximation

> Reference implementation of Sutton & Barto's
> _Reinforcement Learning: An Introduction_ (2nd Edition), Chapter 9

## Overview
Function-approximation prediction: linear value functions, the prediction
objective (VE), semi-gradient TD(0), constant-alpha MC prediction, Fourier
basis, tile coding, and RMS error measurement.

## Exercises and Solutions

- [exercises.md](exercises.md) — Exercises 9.1–9.5 derived from Sections 9.2–9.6
  with solutions, derivations, and coding pointers (`semi_gradient_td0_update`,
  `constant_alpha_mc_update`, `fourier_features`, `TileCoder`,
  `mean_squared_value_error`, `rms_error`, `run_wavelength_prediction`).

## Algorithms Implemented
- [x] — Linear semi-gradient TD(0) for value prediction (`semi_gradient_td0_update`) ✅
- [x] — Constant-alpha MC linear prediction (`constant_alpha_mc_update`) ✅
- [x] — Fourier cosine basis, order 0..m (`fourier_features`) ✅
- [x] — Tile coding for 2D boxes (`TileCoder`) ✅
- [x] — Prediction objective VE / RMS error (`mean_squared_value_error`, `rms_error`) ✅
- [x] — Wavelength demonstration of the prediction objective (`run_wavelength_prediction`,
  `plot_figure_9_wavelength`) ✅

## Book Reference
- Section 9.2: The prediction objective — mean squared value error (VE)
- Section 9.3: Stochastic-gradient and semi-gradient methods
- Section 9.4: Linear methods; feature construction for linear methods
  (Fourier basis, tile coding)
- Section 9.6: Selecting step-size parameters manually

## Not implemented (with justification)
- **Nonlinear/neural-network approximation and kernel methods** — descoped; the
  linear theory here carries the same prediction objective, and NN training
  infrastructure is out of this repo's pedagogical scope.
- **Episodic semi-gradient control** — this is Chapter 10 and is implemented there.
- **No standalone `figures.ipynb` and no new PNGs** — the notebooks below own
  the inline charts; this repository's book-scale figure pipeline is unchanged.

## Jupyter notebooks

The notebooks are the authoritative learning artifacts. Each is a
self-contained inline copy: no imports from `chapter_09` or `rl_envs`, every
parameter explained locally, reproducible from a central
`SEED / RUNS / STEPS / SCALE` block, and re-executed by
`bash scripts/run_notebooks.sh`. The `.py` files remain for the root test
suite and may drift.

- `notebooks/environments/features.ipynb` — inline `fourier_features`,
  `TileCoder`, RBF helpers and `WavelengthTask`; owns the feature pictures
  **Sutton & Barto (2nd ed.), Fig. 9.3, 9.4, 9.10, 9.11 and 9.13**.
- `notebooks/chapter_09/value_approximation.ipynb` — `linear_value`,
  `linear_gradient`, `semi_gradient_td0_update`, `constant_alpha_mc_update`,
  `mean_squared_value_error`, `rms_error` and Example 9.1; owns
  **Fig. 9.1 and 9.2** plus illustrative RMS/weight heatmaps.
- `notebooks/chapter_09/comparison.ipynb` — owns **Fig. 9.5** (Fourier vs
  polynomial) and **Fig. 9.8** (feature-width study), plus an illustrative
  semi-gradient TD(0) vs constant-α MC step-size sweep. Fig. 9.8's widths are
  **illustrative**: the book shows interval widths only graphically.
- `notebooks/chapter_09/legacy_tests/` — the archived `chapter_09/tests/`
  suite (reference only). Root `tests/` is unchanged.

Book-scale feature counts, tilings and runs are documented but capped for the
smoke run. All charts are inline in committed outputs; no PNGs, no `config/`
entries and no `scripts/figure_scale.py` changes belong to this migration.

## Figures

Regenerate with `python chapter_09/figures/generate_figures.py` (default
`quick`: 100 states). Figure numbers 9.1/9.2/9.5/9.10 were verified against
the local 2nd-edition PDF, which prints a 1000-state random walk; use
`--scale book` to regenerate at that scale. Episode counts are not printed
and remain repository settings, so the plots stay labelled illustrative.

- `figures/fig_9_1_state_aggregation_mc.png` — state aggregation, gradient MC (Fig. 9.1)
- `figures/fig_9_2_state_aggregation_td.png` — state aggregation with bootstrapping (Fig. 9.2)
- `figures/fig_9_5_fourier_vs_polynomial.png` — Fourier vs polynomial bases (Fig. 9.5)
- `figures/fig_9_10_tilings.png` — single vs multiple tilings (Fig. 9.10)
- `figures/fig_9_3_fourier_1d.png` — 1D Fourier cosine features i=1..4 (Fig. 9.3)
- `figures/fig_9_4_fourier_2d.png` — six 2D Fourier cosine features (Fig. 9.4)
- `figures/fig_9_8_feature_width.png` — coarse-coding feature-width study
  (Fig. 9.8; widths illustrative because the book shows them only graphically)
- `figures/fig_9_11_tile_offsets.png` — uniform vs asymmetric tile-offset
  generalization patterns (Fig. 9.11)
- `figures/fig_9_13_rbf.png` — 1D Gaussian radial basis functions (Fig. 9.13)
- `figures/example_9_1_wavelength_fourier.png` — Fourier-basis fit of cos(2*pi*x) for
  orders 0–5 (illustrative demonstration of Sections 9.2/9.4.5; not a claimed
  numbered book figure — see the book-identity note in `exercises.md`).

## Implementation Notes
- All functions operate on NumPy arrays; import as a package:
  `from chapter_09.solution import ...`.
- The linear semi-gradient TD(0) update is the algorithmic core; unit tests pin
  down its exact arithmetic including the zero-bootstrap terminal case.
- `run_wavelength_prediction` fits the known wave by minimising VE over uniform
  samples; `evaluate_approximation` gives held-out RMS error per order.

## Quick Start
```bash
bash scripts/run_notebooks.sh                  # non-destructive smoke run
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
python -m pytest notebooks/chapter_09/legacy_tests/ -v  # archived reference tests
python -m pytest
ruff check chapter_09/
python scripts/run_quality_gates.py 09
```

---

*Last updated: 2026-11-30*

## Source and license

This chapter is derived from or cites Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (MIT Press, 2018), licensed under CC BY-NC-ND 2.0. See [../license.md](../license.md) and [../credits.md](../credits.md). Repository code is original and released under the MIT License.
