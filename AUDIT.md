# Implementation / Descope Audit

Sutton & Barto, _Reinforcement Learning: An Introduction_ (2nd ed.) reference
repository. Audit date: 2026-11-26.

This document is the single inventory of every item previously labelled
"not implemented", "theory-only" or lacking a coding pointer. Each item is
either **implemented** (with the API that now backs it) or **descoped** with
an explicit reason. The book is the sole source of truth: we never claim an
API reproduces an algorithm when it only illustrates part of it.

---

## Implemented during this audit

| Chapter | Item | API / evidence |
|---|---|---|
| Ch 8 §8.3 | Dyna-Q+ exploration bonus \(r + \kappa\sqrt{\tau}\) | `dyna_q_plus` (bonus on modelled/stale pairs; untried pairs use the zero-reward self-loop default model without a bonus) |
| Ch 8 §8.3 | Blocking / shortcut maze experiments | `ChangingGridworld`, `changing_maze_experiment` |
| Ch 8 ex 8.4 | Bonus in action selection only | `agent="selection_bonus"` in `changing_maze_experiment` |
| Ch 8 §8.4 ex 8.5 | Rod maneuvering | `chapter_08/rod.py`: `RodWorld`, `prioritized_sweeping_known_model`, `value_iteration_known_model`, `shortest_path` |
| Ch 8 §8.6 | Trajectory sampling | `trajectory_sampling_experiment` |
| Ch 8 §8.7 ex 8.6 | RTDP vs value iteration on a racetrack | `chapter_08/rtdp.py` using the shared `rl_envs.racetrack` |
| Ch 8 figures | Verified Fig. 8.3/8.4/8.7–8.10; blocking & shortcut as `example_8_2_*`/`example_8_3_*` (not Fig. 8.5/8.6); Examples 8.4–8.6 | `chapter_08/figures/generate_figures.py` |
| Ch 9 figs 9.1/9.2/9.5/9.10 | Reduced-scale reproductions | `chapter_09/figure_experiments.py`, `chapter_09/figures/generate_figures.py` |
| Ch 2 fig 2.6 | Parameter study of ε-greedy, UCB, gradient bandit and optimistic greedy (1000-step average reward, factors-of-two parameter grids) | `chapter_02.solution.run_parameter_study` / `plot_figure_2_6`, `ch02.fig_2_6_parameter_study` |
| Ch 4 fig 4.1 | Iterative policy evaluation on the 4×4 gridworld (k=0/1/2/3/10/∞ values and all greedy actions) | `chapter_04.solution.small_gridworld_values` / `plot_figure_4_1`, `ch04.fig_4_1_policy_evaluation` |
| Ch 9 figs 9.3/9.4/9.13 | Fourier cosine and Gaussian RBF basis functions from the printed formulas | `chapter_09.figure_experiments.figure_9_3_data` / `figure_9_4_data` / `figure_9_13_data`, `ch09.fig_9_3` / `ch09.fig_9_4` / `ch09.fig_9_13` |
| Ch 9 fig 9.8 | Coarse-coding feature-width learning curves (~50 interval features, α=0.2/n, 10–10240 examples; widths illustrative) | `chapter_09.figure_experiments.figure_9_8_data`, `ch09.fig_9_8` |
| Ch 9 fig 9.11 | Tile-coding generalization patterns for displacement vectors (1,1) and (1,3) | `chapter_09.figure_experiments.figure_9_11_data`, `ch09.fig_9_11` |
| All numbered figures | 104-entry tracked inventory with PDF page/caption and one-line descope reasons | `config/figure_inventory.json`, `tests/test_figure_inventory.py` |
| Ch 10 figs 10.1–10.5 | Reduced-scale reproductions, incl. n-step semi-gradient Sarsa | `chapter_10/figure_experiments.py`, `chapter_10/figures/generate_figures.py` |
| Ch 11 figs 11.2/11.6/11.7 | Expected-update Baird-star reproductions (TDC, emphatic TD) | `chapter_11/figure_experiments.py`, `chapter_11/figures/generate_figures.py` |
| Ch 12 figs 12.3/12.6/12.8/12.10/12.11/12.14 | Reduced-scale reproductions | `chapter_12/figure_experiments.py`, `chapter_12/figures/generate_figures.py` |
| All chapters | Canonical five-part exercise answers (hook, numbered equation + glossary, reasoning chain, intuition check, prediction self-check) | `chapter_XX/exercises.md`, `**Hook.**` → `**Check your understanding.**` markers; house style in `STUDENT_ANSWER_TEMPLATE.md` |

---

## Descoped items (with justification)

All **54 descoped numbered figures** are enumerated in
`config/figure_inventory.json` with their PDF page, extracted caption and a
one-line reason. They fall into these classes: architecture/backup/neural
schematics (no axis or numeric data), external experimental/case-study plots
(no raw data or settings in the text), mazes/tasks whose coordinates are not
printed, and the Chapter 14 TD-model figures whose exact stimulus timing or
microstimulus representation is not executable from the printed text.

### Chapter 5 — Monte Carlo Methods

| Item | Justification |
|---|---|
| Standalone `q_pi` first-visit prediction API | Prediction APIs estimate `v_pi`; action values are computed inside the control routines. Adding a redundant API would duplicate `mc_control_epsilon_greedy`'s averaging logic without new book content. |
| Separate incremental-API variant for weighted importance sampling | The incremental recurrence is used internally (`mc_off_policy_prediction`); exposing a second entry point adds no algorithm. |
| The exact discounted-weighting variant of Ex. 5.9 | The book asks for a derivation/experiment variant rather than a named algorithm; the standard ordinary/weighted IS estimators are implemented and the derivation is answered in `exercises.md`. |

### Chapter 6 — TD Learning

| Item | Justification |
|---|---|
| Part-of-speech / afterstates (§6.8) | Book gives a discussion, not an executable algorithm; no reference task is printed. |
| Double Expected Sarsa (§6.8) | Theory exercise with no pseudocode box; `double_q_learning` covers the related double-estimator idea. |
| Importance-sampling TD(0) prediction (Ex. 6.7) | The book asks for a derivation; off-policy IS *control* is in Ch. 5 and would be duplicated here. |

### Chapter 7 — n-step Methods

| Item | Justification |
|---|---|
| Off-policy n-step IS prediction/control APIs (Ex. 7.4–7.8) | Book supplies derivations/pseudocode only. The repo deliberately keeps its implemented scope to on-policy n-step methods; `exercises.md` gives complete pseudocode and a student-friendly explanation, and marks these as theory-only (no repo API). |
| Modified sum-of-δ online variant (Ex. 7.2) | Not the book's boxed algorithm; the exercise is a comparison question, answered analytically with a proposed experiment. |

### Chapter 9 — On-policy Prediction with Approximation

| Item | Justification |
|---|---|
| off-policy approximation, nonlinear/neural approximation, §9.6+ methods | Explicitly out of scope: those are Chapters 10–13 in the book. `chapter_09/README.md` records the scope decision. |

### Chapter 11 — Off-policy Methods with Approximation

| Item | Justification |
|---|---|
| Emphatic-TD verification machinery | The book discusses emphatic weighting without an executable algorithm suitable for this tabular/linear repository; the exercise answer derives the requirement and explains the verification idea. |

### Chapter 12 — Eligibility Traces

| Item | Justification |
|---|---|
| Dutch-trace **control** (Sarsa(λ)) | The book gives pseudocode discussion only; dutch/true-online **prediction** (`true_online_td_lambda`) is implemented, and the on-policy replacing/clearing Sarsa(λ) variants are implemented. |
| Off-policy IS/Expected-Sarsa trace evaluators (Ex. 12.7–12.13) | Pure algebraic derivations in the book. `watkins_lambda_return` / `watkins_q_lambda` are explicitly *not* presented as implementations of these algorithms. |
| Rigid Tree Backup (Ex. 12.15) | Book labels it a proposed programming exercise without a specification; implementing a guessed algorithm would violate the "never fabricate" rule. |
| Double Expected Sarsa(λ) (Ex. 12.16) | Theory extension with no pseudocode; the answer describes a sound construction. |
| True Online Sarsa(λ) on Mountain Car (Fig. 12.11) | Requires a full tile-coded actor implementation beyond the tabular/linear scope; the implemented variants and their comparison are labelled illustrative. |

### Chapters 14–17 — Psychology / Neuroscience / Applications / Frontiers

| Item | Justification |
|---|---|
| Figures 14.3–14.7 (Egger–Miller, facilitation, second-order conditioning) | The book reports experimental phenomena and reproduces figures from elsewhere; no executable algorithm or data is supplied. |
| Instrumental control, devaluation, cognitive maps beyond the implemented TD model | Book describes experiments qualitatively; no algorithm to implement. |
| Actor–critic / policy-gradient neural implementations in Ch. 15 | Book chapter is descriptive neuroscience; gradient algorithms are covered in Ch. 13. |
| TD-Gammon, checkers, Watson wagering, memory control (Ch. 16) | Case studies with no pseudocode; `rl_envs.pip_race` and the tic-tac-toe/MCTS demo provide the runnable analogues where the book gives one. |
| GVF / auxiliary tasks (Ch. 17) | Frontiers survey; no executable specification. |

---

## Known deviations from the printed figures

Documented per chapter in `chapter_XX/README.md`. Summary:

- Ch 8: maze/rod obstacle coordinates are not printed in the book, so layouts
  are illustrative reconstructions; \(\kappa\) and the trajectory-sampling reward model
  are not printed. On the small reconstructed blocking maze Dyna-Q+ is *worse*
  in phase 1 (the opposite of the book), so those outputs are named
  `example_8_2_*`/`example_8_3_*` and are never cited as Fig. 8.5/8.6.
  Example 8.6 uses a small racetrack (707 states) rather than the book's 9,115.
- Ch 9/10/11: figure identities verified from the local PDF. At `book` scale
  the 1000-state walk (Figs. 9.1/9.2/9.5/9.10) and 2M-step access-control
  experiment (Fig. 10.5) use the printed values; episode counts are not
  printed and remain repository settings. The default `quick` scale uses 100
  walk states and 20k steps. Baird-counterexample panels use expected
  (full-distribution) rather than sampled updates, so they stay illustrative;
  the expected semi-gradient TD update here is stable, while the DP-style
  expected update diverges — only the latter reproduces the book's
  instability panel.
- Ch 12: at `book` scale the random-walk figures use the printed 100
  repetitions; `quick` uses 5. Mountain Car settings are not printed.
  Fig. 12.14 reproduces only two of the book's four panels; the Cart/Pole and
  Puddle World panels are empty with an explicit notice. Earlier
  formula-generated stand-ins were removed — no fabricated data is plotted.
- Ch 3/4/5/6/7/8/11/13 (and Ch 6 Fig. 6.6): run counts or task definitions are
  not printed (or are ambiguous, e.g. Ch 6 §"50,000/10"), so figures stay
  labelled illustrative at every scale. The `fidelity`, `source` and per-scale
  settings for each figure are recorded in `config/figure_settings.json`.
- Axis scales: all 74 committed figure PNGs have an `axis_audit` record in the
  same manifest. Ch 10 Figs. 10.2/10.3 (log y, 100/200/400/1000 ticks, x to
  500, 100-run average) and Fig. 10.4 (log α, 100-run average of the first 50
  episodes) now carry the book's printed scale at `book` scale; their staged
  candidates were visually compared with the PDF and applied after explicit
  sign-off. Other charts keep their scales with a
  recorded rationale — notably Ch 12's clipped RMS axis (the repo's
  high-α curves diverge) and Ch 13 panels whose plotted quantity differs from
  the book's reward curves. No committed PNG was replaced without review.
  Applied PNGs are byte-identical to the reviewed staged candidates.

## Verification

- `python -m pytest -q` — run from the repository root: **678 passed**, including
  all chapter-local test suites (now tracked in Git) and the shared `rl_envs`
  tests. A fresh checkout from tracked files only passes the same suite.
- `python chapter_XX/figures/generate_figures.py` — regenerate a chapter's PNGs
  at `quick` scale. `--scale smoke|book`, `--only`, `--jobs` and `--refresh`
  are available on every generator (see `scripts/figure_scale.py`). All eleven
  generators were rerun: only `fig_6_10_stochastic_wind.png` and
  `fig_8_4_policies.png` differ from the committed versions, and both change
  again on a second identical run — they are unseeded illustrative plots, not
  regressions. `python scripts/figure_scale.py --audit` verifies that every
  tracked PNG has a manifest settings/seed/status entry.
- `python -m ruff check .` — clean under the tracked `ruff.toml` (real defects:
  undefined names, unused imports/variables, import order, whitespace). The
  stricter untracked `pyproject.toml` profile is not used for the public repo.
