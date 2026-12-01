# Reinforcement Learning — Reference Implementations

Reference implementations of selected algorithms and exercises from Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (MIT Press, 2018): <https://mitpress.mit.edu/9780262039246/reinforcement-learning/>.

This repository is a trimmed public snapshot containing only the chapter implementations and this README.

## Chapter index

Each `chapter_XX/` directory is a self-contained Python package with its own tests and notes. See the chapter `README.md` for details, book references, and implementation caveats.

| Chapter directory | Contents (book mapping / notes) |
| --- | --- |
| `chapter_01/` | Introduction (Book Ch. 1) |
| `chapter_02/` | Multi-armed bandits; exploration/optimism (Book Ch. 2, plus folded exploration content formerly in old Ch. 11) |
| `chapter_03/` | Finite Markov decision processes (Book Ch. 3) |
| `chapter_04/` | Dynamic programming (Book Ch. 4) |
| `chapter_05/` | Monte Carlo methods (Book Ch. 5) |
| `chapter_06/` | Temporal-difference learning (Book Ch. 6) |
| `chapter_07/` | n-step bootstrapping (Book Ch. 7) |
| `chapter_08/` | Planning and learning with tabular methods (**Book Chapter 8** — moved from old `chapter_09/`) |
| `chapter_09/` | On-policy prediction with approximation (Book Ch. 9) |
| `chapter_10/` | On-policy control with approximation (Book Ch. 10) |
| `chapter_11/` | Off-policy methods with approximation (Book Ch. 11) |
| `chapter_12/` | Eligibility traces (**Book Chapter 12** — merged old `chapter_08/` (traces) + old `chapter_10/` (Q(λ) Watkins)) |
| `chapter_13/` | Policy gradient methods (Book Ch. 13) |
| `chapter_14/` | Psychology (Book Ch. 14) |
| `chapter_15/` | Neuroscience (Book Ch. 15) |
| `chapter_16/` | Applications and case studies (**Book Chapter 16** — merged old `chapter_16/` + old `chapter_12/` case studies) |
| `chapter_17/` | Frontiers (Book Ch. 17) |

> **Note:** All book chapters 1–17 are now scaffolded as `chapter_XX/` directories matching the book's chapter numbering.

## Known gaps and reproducibility notes

Every plot that claims a book figure number was checked against the local
2nd-edition PDF. Where the book does not print enough detail (cell coordinates,
reward models, step sizes, random seeds) a figure is labelled an
** illustrative demonstration**, not a pixel-level reproduction. The most
important deviations are:

- `chapter_08/`: the blocking/shortcut mazes and rod obstacles are
  reconstructions; κ and the trajectory-sampling reward model are not printed
  in the book. The blocking/shortcut plots reverse the book's phase-1 ordering
  on our small maze, so they are named `example_8_2_*`/`example_8_3_*`, **not**
  Fig. 8.5/8.6. Example 8.6 uses a small racetrack (707 states) instead of the
  book's 9,115-state track.
- `chapter_12/`: at `book` scale the random-walk figures use the book's 100
  repetitions; at the default `quick` scale they use 5. Fig. 12.14 reproduces
  only two of four panels — the Cart/Pole and Puddle World panels are empty
  with an explicit notice (no fabricated data).
- `chapter_09/`–`chapter_11/`: at `book` scale figures 9.1/9.2/9.5/9.10 use
  the book's 1000 walk states and Fig. 10.5 uses 2M access-control steps;
  episode counts are not printed and remain repository settings. Baird's
  counterexample panels use expected rather than sampled updates, so they
  stay illustrative.
- `chapter_03/`–`chapter_16/`: where the book prints no run counts (maze
  coordinates, ambiguous step sizes, unverified figure identities) figures
  stay illustrative at every scale; see each chapter `README.md` and the
  `source` field in `config/figure_settings.json`.
- Every committed figure PNG has an axis-scale decision under `axis_audit` in
  `config/figure_settings.json`: a book citation where a scale is printed,
  otherwise an explicit rationale. `python scripts/figure_scale.py --audit`
  enforces this coverage. Chapter 10 Figs. 10.2/10.3/10.4 now carry the book's
  printed log axes and 100-run averages in their `book` presets; the staged
  candidates were reviewed against the PDF and applied.

## Numbered-figure audit

`config/figure_inventory.json` tracks all **104** numbered figure labels in the
17 local `chapter_XX/chapter_XX.pdf` files. Each entry records its chapter,
label, PDF page, extracted caption, status and implementation pointer:

- `already_implemented` (43) — chart already had a committed asset/runner spec.
- `implemented_missing` (7) — reproducible chart added in this audit: Fig. 2.6
  (`ch02.fig_2_6_parameter_study`), Fig. 4.1
  (`ch04.fig_4_1_policy_evaluation`), and Figs. 9.3/9.4/9.8/9.11/9.13
  (`ch09.fig_9_3`, `ch09.fig_9_4`, `ch09.fig_9_8`, `ch09.fig_9_11`,
  `ch09.fig_9_13`). Their candidates were generated through
  `scripts/figure_scale.py --stage`, visually reviewed against the PDF,
  approved, and applied with `--apply`; committed PNGs are byte-identical to
  the reviewed staged candidates.
- `descoped` (54) — diagram, photograph, external case-study plot, or task
  whose printed specification is incomplete. Each entry has a one-line,
  PDF-cited reason; examples include Ch. 8 blocking/shortcut mazes (maze
  coordinates not printed), Ch. 14 TD-model figures (stimulus timing/schedule
  only graphical, microstimulus representation not implemented), and Ch. 15/16
  experimental/case-study data (raw data absent from the text).

Filename shifts are recorded in the inventory rather than renamed: book
Fig. 6.3 is `fig_6_6_td_control_performance.png`; book Figs. 8.2/8.3/8.6–8.9
are the `fig_8_3_*`/`fig_8_4_*`/`fig_8_7_*`–`fig_8_10_*` assets; book
Figs. 11.5/11.6 are the `fig_11_6_*`/`fig_11_7_*` assets. Fig. 12.14 is a
partial reproduction (Mountain Car and Random Walk panels only). Fig. 9.8 is
labelled `illustrative` because the book prints the number of features,
`alpha = 0.2/n` and example counts but shows the interval widths only
graphically.

## Regenerating figures

Every generator delegates to the shared runner in `scripts/figure_scale.py`:

```bash
python chapter_12/figures/generate_figures.py           # quick scale (safe default)
python chapter_12/figures/generate_figures.py --scale book --jobs 8
python chapter_12/figures/generate_figures.py --scale smoke --only ch12.random_walk
python scripts/figure_scale.py --chapter 12 --scale book --refresh
python scripts/figure_scale.py --list                   # all 60 registered figures
python scripts/figure_scale.py --audit                  # manifest / PNG coverage
```

Scales: `smoke` (tiny, staged), `quick` (fast verification, writes the tracked
PNGs), `book` (printed settings, staged for review). Runs are cacheable and
resumable in git-ignored `chapter_XX/figures/.cache/` (per-seed NPZ chunks);
`--refresh` invalidates them. Cache keys include the resolved settings, the
seed list and a hash of the relevant source files, so editing an algorithm
never silently reuses stale data. `book` candidates are written to
`.cache/staged/` and only replace the committed PNG after visual sign-off:

```bash
python scripts/figure_scale.py --chapter 12 --scale book --apply
```

`config/figure_settings.json` records each figure's settings, seeds, source
citation, cache key, status and PNG checksum.

`AUDIT.md` is the complete inventory of items that are **not implemented** or
**theory-only**, with a justification for each; it also lists what was
implemented during the book-alignment work. Exercise writeups in
`chapter_XX/exercises.md` follow the house style in
[`STUDENT_ANSWER_TEMPLATE.md`](STUDENT_ANSWER_TEMPLATE.md):
a conversational hook, a numbered formal equation with a symbol glossary, a
reasoning chain, an intuition check, and a prediction-style self-check. The
same guide's code standard governs `chapter_XX/solution.py`: one readable
function per algorithm, comments that explain why loops exist, and named
constants instead of magic numbers.

## Chapter renumbering provenance

To make `chapter_XX/` map to *Sutton & Barto (2nd ed.)* Chapter XX, the repository's historical section-based numbering was reconciled with the book:

- Old `chapter_09/` (Planning and Learning — **Book Ch. 8**) → now `chapter_08/`.
- Old `chapter_08/` (Eligibility Traces — **Book Ch. 12**) merged with old `chapter_10/` (Watkins's Q(λ) — book §12.10) → now `chapter_12/`.
- Old `chapter_11/` (Exploration — derived from book §§2.6–2.7) folded into `chapter_02/`.
- Old `chapter_12/` (Case studies — **Book Ch. 16**) merged into `chapter_16/`.



## Per-chapter layout

Chapters typically include:

- `README.md` — chapter overview, implemented algorithms/exercises, book references, and caveats
- `exercises.md` — exercise writeups/solutions where provided
- `pseudocode.py` — pseudocode with book-step mapping where provided
- `solution.py` and/or `exercise_*.py` — Python implementations
- `figures/` — generated plots reproducing or demonstrating book experiments/examples where feasible
- `tests/` — pytest test suite (some chapters also include `__init__.py`)

Not every chapter contains every file above; consult the chapter directory for its exact contents.

Shared environments and agents reused across chapters live in the tracked `rl_envs/` package (e.g. `BlackjackEnv`, `RandomWalkEnv`, `WindyGridWorld`, `GridWorld`, `Example41GridWorld`, `MountainCarEnv`, `TicTacToe` + MCTS, `PipRaceEnv`, the four-room GridWorld and option utilities). Chapter modules re-export the names they use, so existing imports keep working. Unit tests for the shared package live in `tests/test_rl_envs.py`.

Plot-generating helpers (e.g. `plot_*` / `figure_*` functions) are provided in the chapter implementation modules where applicable. They save figures when called with a `save_path` and include docstring/comments referencing the relevant Sutton & Barto (2nd ed.) sections/figures and any simplifications.

## Notebooks (Chapter 2 pilot)

Chapter 2 is the pilot for self-contained Jupyter notebooks that become the
authoritative learning artifacts for a chapter. Layout:

- `notebooks/environments/bandit_testbed.ipynb` — the k-armed testbed, with
  **Fig. 2.1** inline.
- `notebooks/chapter_02/bandits.ipynb` — each algorithm described and implemented
  inline, with **Figs. 2.2, 2.3 and 2.5** created immediately after the algorithm
  they demonstrate.
- `notebooks/chapter_02/comparison.ipynb` — cross-algorithm comparisons and
  parameter studies: **Figs. 2.4 and 2.6**.
- `notebooks/chapter_02/legacy_tests/` — the archived, no-longer-primary
  `chapter_02/tests/` suite (imports `chapter_02.solution` for reference only).

**Chart placement rule:** a chart demonstrating a single algorithm is created
inline in that algorithm's notebook section; a chart that compares algorithms or
sweeps parameters goes in `comparison.ipynb`. There is deliberately no standalone
`figures.ipynb`. Notebooks are self-contained inline copies (no imports from
`chapter_02` or `rl_envs`) and are the source of truth going forward; the older
`chapter_02/*.py` files remain for the root test suite and are allowed to drift.
Inline notebook charts are rendered in committed outputs, are demonstrations
rather than byte-identical reproductions, and write **no PNG files** — they are
therefore outside the `figure_scale.py --audit` manifest (the "every committed
figure PNG" statement above applies only to PNGs under `chapter_*/figures/`).
A few extra charts illustrate agent executions (non-stationary drift,
contextual-bandit learning, gridworld Q-learning progress and an exploration-rule
comparison); they are labelled "illustrative (not a book figure)", follow the same
placement rule and are not registered in the figure manifest. The notebooks also
carry the numbered pseudocode from `chapter_02/pseudocode.py` as markdown cells
and explain every function parameter inline, so no cross-references into the
`.py` files are needed to read them.

Smoke check (manual; the repository has no CI):

```bash
bash scripts/run_notebooks.sh           # non-destructive: outputs to a temp dir
bash scripts/run_notebooks.sh --inplace # intentionally refresh committed outputs
```

Every notebook uses the `python3` kernel and is executed with
`jupyter nbconvert --execute` (invoked as `python -m nbconvert` so it works even
when the Jupyter scripts are not on `PATH`); the script stops at the first error.

## Notebooks (Chapter 1)

Chapter 1 (book Ch. 1, "What is Reinforcement Learning?") follows the same
self-contained notebook pattern:

- `notebooks/environments/gridworld.ipynb` — the §1.3 4×4 gridworld inline, one
  seeded episode, and **Fig. 1.2** as an inline book-labelled diagram/schematic.
- `notebooks/chapter_01/introduction.ipynb` — the six core concepts, Exercises
  1.1–1.5 with short worked answers, the three numbered pseudocode blocks from
  `chapter_01/pseudocode.py` (each with its two markdown explanation cells), a
  §4.1 value-iteration preview, and two illustrative charts (a seeded episode
  trace and discounted return vs γ for one fixed trajectory).
- `notebooks/chapter_01/comparison.ipynb` — a seeded random-vs-hand-coded return
  comparison and a γ sweep. These are non-book comparisons and live here rather
  than inline with the environment.
- `notebooks/chapter_01/legacy_tests/` — the archived `chapter_01/tests/` suite
  (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Fig. 1.2 is a book *diagram*: it
keeps the label "Sutton & Barto (2nd ed.), Fig. 1.2" and is rendered as an inline
schematic, since the book prints no numeric data for it. Every other chart is
titled "Illustrative (not a book figure)". A chart demonstrating one environment
or algorithm is created inline in that section; parameter studies and
multi-policy comparisons go in `comparison.ipynb`. All charts are rendered inline
in committed notebook outputs: **no PNG files** are written, no
`config/figure_settings.json` entries are added, and `scripts/figure_scale.py` is
unchanged — the audit above still applies only to `chapter_*/figures/` PNGs. The
notebooks are self-contained inline copies (no imports from `chapter_01` or
`rl_envs`) and are the authoritative learning artifacts; the `chapter_01/*.py`
files remain for the root test suite and are allowed to drift. There is
deliberately no standalone `figures.ipynb`. Use the smoke check from the previous
section to re-execute all notebooks.

## Notebooks (Chapter 3)

Chapter 3 (book Ch. 3, "Finite Markov Decision Processes") follows the same
self-contained notebook pattern:

- `notebooks/environments/finite_mdp.ipynb` — the inline `FiniteMDP`, the
  recycling-robot and 5×5 gridworld factories, one seeded episode per task,
  and **Fig. 3.3** (recycling robot) and **Fig. 3.5** (gridworld value panels)
  rendered inline. Fig. 3.5 keeps its "illustrative panel" label.
- `notebooks/chapter_03/mdp_foundations.ipynb` — Algorithms 3.1–3.4 (MDP
  definition, returns, softmax policy and Bellman backups/exact solves) with
  verbatim numbered pseudocode, worked Exercise 3.1/3.4/3.5/3.7/3.9/3.10/3.11/
  3.12/3.13/3.14/3.16 writeups, self-checks, and two illustrative charts
  (softmax probability vs temperature, Bellman-residual decay).
- `notebooks/chapter_03/comparison.ipynb` — illustrative comparisons of
  iterative policy evaluation vs value iteration on the 5×5 gridworld
  (policy agreement, value RMSE, iteration counts) and a γ sweep.
- `notebooks/chapter_03/legacy_tests/` — the archived `chapter_03/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Book figures 3.3 and 3.5 keep the
"Sutton & Barto (2nd ed.), Fig. X.Y" label and live only in the environment
notebook; all comparison and parameter-sweep charts are titled
"Illustrative (not a book figure)" and live in `comparison.ipynb` or beside the
single algorithm they demonstrate. Everything is rendered inline in committed
outputs: **no PNG files, no `config/figure_settings.json` entries and no
`scripts/figure_scale.py` changes**, so the audit above still applies only to
`chapter_*/figures/` PNGs. The notebooks are self-contained inline copies (no
imports from `chapter_03` or `rl_envs`) and are the authoritative learning
artifacts; `chapter_03/*.py` files remain for the root test suite and may drift.
There is deliberately no standalone `figures.ipynb`. Use the smoke check from
the Chapter 2 section to re-execute all notebooks.

## Notebooks (Chapter 4)

Chapter 4 (book Ch. 4, "Dynamic Programming") follows the same self-contained
notebook pattern:

- `notebooks/environments/dp_tasks.ipynb` — the inline `JacksCarRentalMDP` with
  exact Poisson tails, the gambler's chain and the small 4×4 gridworld, one
  seeded transition per task, and **Fig. 4.2** (car-rental policy sequence and
  value panels) rendered inline. Fig. 4.2 keeps its "illustrative
  demonstration" label; the Exercise 4.5 parking-fee/free-shuttle variant is a
  modification, not the book's Fig. 4.2 result.
- `notebooks/chapter_04/dynamic_programming.ipynb` — Algorithms 4.1–4.4
  (policy evaluation in-place/Jacobi, policy improvement, policy iteration,
  value iteration) and Exercise 4.1 (gambler's problem), each with verbatim
  numbered pseudocode, a plain-language explanation cell, inline
  implementations, self-checks and "Try it yourself" cells; **Fig. 4.1** and
  **Fig. 4.3** plus two illustrative charts (Bellman-error convergence and the
  gambler's γ sensitivity) are rendered inline.
- `notebooks/chapter_04/comparison.ipynb` — illustrative value-vs-policy
  iteration (iterations and runtime vs threshold), an expected-vs-sampled
  backup diagnostic, and the Exercise 4.5 modified car-rental comparison.
- `notebooks/chapter_04/legacy_tests/` — the archived `chapter_04/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Book figures 4.1–4.3 keep the
"Sutton & Barto (2nd ed.), Fig. X.Y" label; Figs. 4.2/4.3 stay illustrative per
the chapter README, and cross-method or parameter-sweep charts are titled
"Illustrative (not a book figure)". Everything is rendered inline in committed
outputs: **no PNG files, no `config/figure_settings.json` entries and no
`scripts/figure_scale.py` changes**, so the audit above still applies only to
`chapter_*/figures/` PNGs. The notebooks are self-contained inline copies (no
imports from `chapter_04` or `rl_envs`) and are the authoritative learning
artifacts; `chapter_04/*.py` files remain for the root test suite and may
drift. Jack's car rental runs at reduced sweeps, with book-scale settings
documented in the notebooks. There is deliberately no standalone
`figures.ipynb`. Use the smoke check from the Chapter 2 section to re-execute
all notebooks.

## Notebooks (Chapter 5)

Chapter 5 (book Ch. 5, "Monte Carlo methods") follows the same self-contained
notebook pattern:

- `notebooks/environments/mc_tasks.ipynb` — the inline `BlackjackEnv`, a
  **minimal inline copy** of `RacetrackEnv` (Exercises 5.8/5.9) and
  `OneStateIsEnv` (Example 5.5), one seeded episode and return per task, plus
  an illustrative racetrack trace. No book figure is owned here.
- `notebooks/chapter_05/monte_carlo.ipynb` — Algorithms 5.1 (first-/every-visit
  prediction), 5.3 (on-policy ε-greedy control), 5.4/5.5 (weighted and
  ordinary importance sampling), Monte Carlo ES with the exploring-starts
  flag, and Exercise 5.1. Each has verbatim numbered pseudocode, a
  plain-language explanation cell, an inline implementation, self-checks and
  a "Try it yourself" cell. **Fig. 5.1** (Blackjack value functions) and
  **Fig. 5.2** (optimal policy/value) are rendered inline, together with an
  illustrative learning curve and visit-count heatmap.
- `notebooks/chapter_05/comparison.ipynb` — **Fig. 5.3** (importance-sampling
  error) and **Fig. 5.4** (ordinary-IS instability) plus first-vs-every-visit
  and weighted-vs-ordinary IS comparisons; ratios are logged and clipped and
  the infinite-variance example is documented.
- `notebooks/chapter_05/legacy_tests/` — the archived `chapter_05/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Book figures 5.1–5.4 keep the
"Sutton & Barto (2nd ed.), Fig. X.Y" labels and remain illustrative
demonstrations per the chapter README; extra charts are titled "Illustrative
(not a book figure)". Everything is rendered inline in committed outputs:
**no PNG files, no `config/figure_settings.json` entries and no
`scripts/figure_scale.py` changes**, so the audit above still applies only to
`chapter_*/figures/` PNGs. The notebooks are self-contained inline copies (no
imports from `chapter_05` or `rl_envs`) and are the authoritative learning
artifacts; `chapter_05/*.py` files remain for the root test suite and may
drift. Episode counts are capped for the smoke run with book-scale settings
documented in the notebooks. There is deliberately no standalone
`figures.ipynb`. Use the smoke check from the Chapter 2 section to re-execute
all notebooks.

## Notebooks (Chapter 6)

Chapter 6 (book Ch. 6, "Temporal-difference learning") follows the same
self-contained notebook pattern:

- `notebooks/environments/td_tasks.ipynb` — inline `RandomWalkEnv` with the
  exact values of Example 6.2, `WindyGridWorld` in its standard, king's-moves
  (9-action) and stochastic-wind variants, `CliffWalkingEnv` and
  `MaximizationBiasMDP`; one seeded step/episode per task plus an illustrative
  task map. No book figure is owned here.
- `notebooks/chapter_06/td_prediction.ipynb` — Algorithm 6.1 (TD(0)), Algorithm
  6.3 (TD(λ) with accumulating/replacing traces), constant-α MC, batch TD/MC
  (Example 6.3) and Exercise 6.1. Each has verbatim numbered pseudocode, a
  plain-language explanation cell, an inline implementation, self-checks and
  a "Try it yourself" cell, plus an illustrative single-run value trajectory.
- `notebooks/chapter_06/td_control.ipynb` — Sarsa (Algorithm 6.4), Q-learning
  (Algorithm 6.2), Expected Sarsa and Double Q-learning, with **Figs. 6.3,
  6.4, 6.7, 6.9 and 6.10** rendered inline under their example sections and an
  illustrative episode-length curve. Each windy-gridworld caption names the
  standard, king's-moves or stochastic-wind variant.
- `notebooks/chapter_06/comparison.ipynb` — **Fig. 6.2** (batch TD vs MC), the
  averaged Example 6.2 TD-vs-MC study, **Fig. 6.6** (α sweep of Sarsa /
  Q-learning / Expected Sarsa on cliff walking), and an illustrative cliff
  reward comparison. Reduced run counts versus book-scale settings are
  documented in each chart's interpretation paragraph.
- `notebooks/chapter_06/legacy_tests/` — the archived `chapter_06/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Book figures keep the
"Sutton & Barto (2nd ed.), Fig. X.Y" label; extra charts are titled
"Illustrative (not a book figure)". Everything is rendered inline in committed
outputs: **no PNG files, no `config/figure_settings.json` entries and no
`scripts/figure_scale.py` changes**, so the audit above still applies only to
`chapter_*/figures/` PNGs. The notebooks are self-contained inline copies (no
imports from `chapter_06` or `rl_envs`) and are the authoritative learning
artifacts; `chapter_06/*.py` files remain for the root test suite and may
drift. Episode/run counts are capped for the smoke run with book-scale
settings documented in the notebooks. There is deliberately no standalone
`figures.ipynb`. Use the smoke check from the Chapter 2 section to re-execute
all notebooks.

## Notebooks (Chapter 7)

Chapter 7 (book Ch. 7, "n-step bootstrapping") follows the same self-contained
notebook pattern:

- `notebooks/environments/random_walk_19.ipynb` — the inline 19-state walk
  (`A`..`S`, start `J`, terminal rewards −1/+1, exact values −0.9…+0.9), the
  `_sample_walks` shared-walk sampler, one seeded walk and its return, and an
  illustrative exact-value line. No book figure is owned here.
- `notebooks/chapter_07/n_step_methods.ipynb` — Book Steps 7.1 (n-step TD
  prediction), 7.2 (n-step Sarsa), 7.5 (n-step Tree Backup) and 12.2-acc
  (Sarsa(λ)), each with verbatim numbered pseudocode, a plain-language
  explanation, an inline implementation and self-checks; Exercises 7.1–7.8
  are mapped honestly, with 7.4–7.8 marked theory-only. Two illustrative
  charts (the n-step target sequence and an n-step Sarsa learning curve) are
  rendered inline.
- `notebooks/chapter_07/comparison.ipynb` — **Fig. 7.2** (RMS error vs α for
  several n) and its shared-walk protocol, with the repository's α grid
  (α = 0, 0.1, …, 1.0) documented explicitly.
- `notebooks/chapter_07/legacy_tests/` — the archived `chapter_07/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Fig. 7.2 keeps the
"Sutton & Barto (2nd ed.), Fig. 7.2" label and lives **only** in
`comparison.ipynb`; extra charts are titled "Illustrative (not a book
figure)". Everything is rendered inline in committed outputs: **no PNG files,
no `config/figure_settings.json` entries and no `scripts/figure_scale.py`
changes**, so the audit above still applies only to `chapter_*/figures/` PNGs.
The notebooks are self-contained inline copies (no imports from `chapter_07`
or `rl_envs`) and are the authoritative learning artifacts; `chapter_07/*.py`
files remain for the root test suite and may drift. Repetition counts are
capped for the smoke run with book-scale settings documented in the notebooks.
There is deliberately no standalone `figures.ipynb`. Use the smoke check from
the Chapter 2 section to re-execute all notebooks.

## Notebooks (Chapter 8)

Chapter 8 (book Ch. 8, "Planning and Learning with Tabular Methods") follows
the same self-contained notebook pattern:

- `notebooks/environments/planning_tasks.ipynb` — the inline stochastic
  gridworld, `ChangingGridworld` with a barrier swap, the 20×20 rod MDP
  (36 orientations, 4 actions) and the small racetrack; one seeded transition
  each, plus explicit maze/rod reconstruction caveats. No book figure here.
- `notebooks/chapter_08/planning.ipynb` — book-step §§8.1/8.3 distribution
  models, §8.2 Tabular Dyna-Q / Dyna-Q+, Exercise 8.4 selection-only bonus,
  §8.4 `PriorityQueue` + prioritized sweeping, and §8.5 expected updates;
  renders **Sutton & Barto (2nd ed.), Fig. 8.3** (Dyna maze),
  **Fig. 8.7** (backup diagrams) and Examples 8.4/8.5 inline. Two extra charts
  (planning backups vs episode, scaled-maze solved-path trace) are labelled
  "Illustrative (not a book figure)".
- `notebooks/chapter_08/decision_time_planning.ipynb` — §8.6 trajectory
  sampling, §8.7 RTDP vs value iteration on a small racetrack (Example 8.6),
  and §8.8 heuristic search with **Sutton & Barto (2nd ed.), Fig. 8.10**
  rendered inline.
- `notebooks/chapter_08/comparison.ipynb` — **Sutton & Barto (2nd ed.),
  Fig. 8.8** (expected/sample update efficiency) and **Fig. 8.9**
  (trajectory sampling), plus the blocking/shortcut maze comparisons
  (`example_8_2`, `example_8_3`). These two mazes are explicitly **illustrative,
  not book Figs. 8.5/8.6**: the reconstructed layout reverses the book's
  phase-1 ordering and Dyna-Q+ behaves differently here.
- `notebooks/chapter_08/legacy_tests/` — the archived `chapter_08/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Numbered book figures keep the
"Sutton & Barto (2nd ed.), Fig. X.Y" label in the notebook title and live only
in the notebook named above. Examples 8.4–8.6 and all extra charts are labelled
"Illustrative (not a book figure)". Charts are inline in committed outputs:
**no PNG files, no `config/figure_settings.json` entries and no
`scripts/figure_scale.py` changes**. The notebooks are self-contained inline
copies (no imports from `chapter_08` or `rl_envs`) and are the authoritative
learning artifacts; `chapter_08/*.py` (including `rod.py` and `rtdp.py`)
remain for the root test suite and may drift. Reruns are seeded by the central
`SEED / RUNS / STEPS / SCALE` block; book-scale settings are documented but
capped for smoke runs. `bash scripts/run_notebooks.sh` re-executes **every**
notebook, so back up Chapters 1–7 outputs before using `--inplace`. There is
deliberately no standalone `figures.ipynb`.

**Smoke Quick Start.**

```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

## Notebooks (Chapter 9)

Chapter 9 (book Ch. 9, "On-policy Prediction with Approximation") follows the
same self-contained notebook pattern:

- `notebooks/environments/features.ipynb` — inline `fourier_features`,
  `TileCoder`, RBF helpers and `WavelengthTask`; owns the feature-basis
  visualizations **Sutton & Barto (2nd ed.), Fig. 9.3, Fig. 9.4, Fig. 9.10,
  Fig. 9.11 and Fig. 9.13**.
- `notebooks/chapter_09/value_approximation.ipynb` — Book Steps 9.2
  (constant-α MC), 9.3–9.4 (semi-gradient TD(0)), 9.4.5 (Fourier) and 9.6
  (VE/RMS) with Example 9.1; owns **Sutton & Barto (2nd ed.), Fig. 9.1 and
  Fig. 9.2** plus "Illustrative (not a book figure)" RMS/weight diagnostics.
- `notebooks/chapter_09/comparison.ipynb` — owns **Sutton & Barto (2nd ed.),
  Fig. 9.5** (Fourier vs polynomial) and **Fig. 9.8** (feature-width study),
  plus an illustrative TD(0)-vs-MC step-size sweep. Fig. 9.8's numeric widths
  are explicitly illustrative because the book prints them only graphically.
- `notebooks/chapter_09/legacy_tests/` — the archived `chapter_09/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Numbered book figures keep the
"Sutton & Barto (2nd ed.), Fig. X.Y" label in the notebook title and live only
in the notebook named above; extra charts are labelled "Illustrative (not a
book figure)". Charts are inline in committed outputs: **no PNG files, no
`config/figure_settings.json` entries and no `scripts/figure_scale.py`
changes**. These notebooks are self-contained inline copies (no imports from
`chapter_09` or `rl_envs`) and are the authoritative learning artifacts;
`chapter_09/*.py` remain for the root test suite and may drift. Reruns are
seeded by the central `SEED / RUNS / STEPS / SCALE` block; book-scale feature
counts, tilings and runs are documented but capped for smoke runs.
`bash scripts/run_notebooks.sh` re-executes **every** notebook, so back up
other chapters' outputs before using `--inplace`. There is deliberately no
standalone `figures.ipynb`.

**Smoke Quick Start.**

```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

## Notebooks (Chapter 10)

Chapter 10 (book Ch. 10, "On-policy Control with Approximation") follows the
same self-contained notebook pattern:

- `notebooks/environments/control_tasks.ipynb` — inline `MountainCarEnv` and
  `AccessControlQueue` with their position/velocity bounds, gravity/thrust
  constants, queue capacities, arrival probabilities and `+8`/`+1` service
  rewards; one seeded transition sequence per task plus an illustrative
  queue trace. No book figure is owned here.
- `notebooks/chapter_10/control_with_approximation.ipynb` — Book Step 10.1
  (Algorithm 10.1, episodic semi-gradient Sarsa with tile coding) and
  Book Steps 10.2/10.3 (average-reward differential Sarsa), each with
  verbatim numbered pseudocode and a plain-language explanation before the
  code; owns **Sutton & Barto (2nd ed.), Fig. 10.1** (cost-to-go) plus the
  Example 10.1 and 10.2 charts, both labelled "Illustrative (not a book
  figure)".
- `notebooks/chapter_10/comparison.ipynb` — owns **Sutton & Barto (2nd ed.),
  Fig. 10.2** (α sweep), **Fig. 10.3** (n = 1 vs 8), **Fig. 10.4** (α × n
  grid) and **Fig. 10.5** (access-control policy/value study). Fig. 10.5's
  book setting of **2,000,000 steps is explicitly reduced** to 4,000 here;
  the 100-run averaging and log axes of Figs. 10.2–10.4 are likewise reduced.
- `notebooks/chapter_10/legacy_tests/` — the archived `chapter_10/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Numbered book figures keep the
"Sutton & Barto (2nd ed.), Fig. X.Y" label in the notebook title and live only
in the notebook named above; all other charts are labelled "Illustrative (not
a book figure)". Charts are inline in committed outputs: **no PNG files, no
`config/figure_settings.json` entries and no `scripts/figure_scale.py`
changes**. These notebooks are self-contained inline copies (no imports from
`chapter_10` or `rl_envs`) and are the authoritative learning artifacts;
`chapter_10/*.py` remain for the root test suite and may drift. Reruns are
seeded by the central `SEED / RUNS / STEPS / SCALE` block; book-scale figures
are documented but capped for smoke runs. `bash scripts/run_notebooks.sh`
re-executes **every** notebook, so back up other chapters' outputs before
using `--inplace`. There is deliberately no standalone `figures.ipynb`.

**Smoke Quick Start.**

```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

## Notebooks (Chapter 11)

Chapter 11 (book Ch. 11, "Off-policy Methods with Approximation") follows the
same self-contained notebook pattern:

- `notebooks/environments/baird.ipynb` — the inline asymmetric seven-state
  star, behavior/target distributions, `Phi`, `D`, `Pi` and the **exact**
  `projected_bellman_solution`; one seeded sampled transition and an
  illustrative stationary-distribution chart. No book figure is owned here.
- `notebooks/chapter_11/off_policy_approximation.ipynb` — Algorithm 11.1
  (`SemiGradientOffPolicyAgent`), Example 11.1, MSPBE / gradient descent and
  the repository's TDC and emphatic-TD variants, each preceded by verbatim
  numbered pseudocode and a plain-language explanation. Owns **Sutton &
  Barto (2nd ed.), Fig. 11.2, Fig. 11.6 and Fig. 11.7** plus the illustrative
  `example_11_1_divergence` and `example_11_2_mspbe` charts.
- `notebooks/chapter_11/comparison.ipynb` — semi-gradient off-policy TD vs TDC
  vs emphatic TD (RMS value error, MSPBE, weight norm) and expected-vs-sampled
  updates on the same star; every chart is labelled "Illustrative (not a book
  figure)".
- `notebooks/chapter_11/legacy_tests/` — the archived `chapter_11/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Numbered book figures keep the
"Sutton & Barto (2nd ed.), Fig. X.Y" label and live only in
`off_policy_approximation.ipynb`; every other chart is titled "Illustrative
(not a book figure)". **The repository's Baird figures use expected
(full-distribution) updates, not sampled transitions**, so they remain
illustrative reproductions; the sampled divergence is shown separately.
Charts are inline in committed outputs: **no PNG files, no
`config/figure_settings.json` entries and no `scripts/figure_scale.py`
changes**. These notebooks are self-contained inline copies (no imports from
`chapter_11` or `rl_envs`) and are the authoritative learning artifacts;
`chapter_11/*.py` remain for the root test suite and may drift. Reruns are
seeded by the central `SEED / RUNS / STEPS / SCALE` block; book-scale run
counts are documented but capped. `bash scripts/run_notebooks.sh` re-executes
**every** notebook, so back up other chapters' outputs before using
`--inplace`. There is deliberately no standalone `figures.ipynb`.

**Smoke Quick Start.**

```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

## Notebooks (Chapter 12)

Chapter 12 (book Ch. 12, "Eligibility Traces") follows the same self-contained
notebook pattern:

- `notebooks/environments/trace_tasks.ipynb` — the inline 19-state random walk
  with exact values, a small three-state Watkins-Q MDP and a minimal Mountain
  Car, each with one seeded trajectory. No book figure is owned here.
- `notebooks/chapter_12/eligibility_traces.ipynb` — TD(λ) with accumulating and
  replacing traces, Sarsa(λ) replacing/clearing, true online TD(λ) and
  Watkins's Q(λ), each preceded by verbatim numbered pseudocode and a
  plain-language explanation. Owns **Sutton & Barto (2nd ed.), Fig. 12.3,
  Fig. 12.6, Fig. 12.8, Fig. 12.10 and Fig. 12.11** plus illustrative Examples
  12.1/12.2. The repository's legacy `algorithm_8.x` pseudocode labels are
  documented as a mapping quirk.
- `notebooks/chapter_12/comparison.ipynb` — owns **Sutton & Barto (2nd ed.),
  Fig. 12.14** as a *partial* four-panel reproduction: the random-walk and
  Mountain-Car panels contain data, while the Cart/Pole and Puddle World panels
  are explicitly empty with **no fabricated data**. Also holds the
  accumulating-vs-replacing-vs-clearing trace comparisons.
- `notebooks/chapter_12/legacy_tests/` — the archived `chapter_12/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Numbered book figures keep the
"Sutton & Barto (2nd ed.), Fig. X.Y" label and live only in
`eligibility_traces.ipynb`, except Fig. 12.14 which lives in
`comparison.ipynb` with its empty panels explicitly noted; every other chart
is titled "Illustrative (not a book figure)". Charts are inline in committed
outputs: **no PNG files, no `config/figure_settings.json` entries and no
`scripts/figure_scale.py` changes**. These notebooks are self-contained inline
copies (no imports from `chapter_12` or `rl_envs`) and are the authoritative
learning artifacts; `chapter_12/*.py` remain for the root test suite and may
drift. Reruns are seeded by the central `SEED / RUNS / STEPS / SCALE` block;
the book's random-walk figures use **100 repetitions** while the notebooks use
reduced counts (documented under each figure). `bash scripts/run_notebooks.sh`
re-executes **every** notebook, so back up other chapters' outputs before
`--inplace`. There is deliberately no standalone `figures.ipynb`.

**Smoke Quick Start.**

```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

## Notebooks (Chapter 13)

Chapter 13 (book Ch. 13, "Policy Gradient Methods") follows the same
self-contained notebook pattern:

- `notebooks/environments/policy_gradient_envs.ipynb` — inline
  `PolicyEnvironment`, the three-state `ShortCorridorEnv` (Example 13.1) and
  the `GaussianPolicy` parameterization; one seeded episode per task and the
  `example_13_1_policy_gradient_demo` rendered inline. No book figure is owned
  here.
- `notebooks/chapter_13/policy_gradient.ipynb` — Book Steps 13.2–13.7 (policy
  gradient theorem check, REINFORCE, REINFORCE with baseline, one-step
  actor-critic, the continuing variant and Gaussian policies), each with
  verbatim numbered pseudocode and a plain-language explanation before its
  code. Owns an illustrative softmax probability-evolution chart.
- `notebooks/chapter_13/short_corridor.ipynb` — Example 13.1 with
  `short_corridor_value_gradient`, exact value ascent, `ShortCorridorREINFORCE`
  and Monte-Carlo cross-checks; owns **Sutton & Barto (2nd ed.), Fig. 13.1**
  and **Fig. 13.2** plus an illustrative episode-return trace.
- `notebooks/chapter_13/comparison.ipynb` — seeded REINFORCE /
  REINFORCE-with-baseline / actor-critic mean return and variance on the same
  task, plus a Gaussian log-probability visualization. Every chart is labelled
  "Illustrative (not a book figure)".
- `notebooks/chapter_13/legacy_tests/` — the archived `chapter_13/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Fig. 13.1 and Fig. 13.2 keep the
"Sutton & Barto (2nd ed.), Fig. X.Y" label and live only in
`short_corridor.ipynb`; they are illustrative reproductions because the book's
figure identities and run counts are not verifiable from the local PDF summary.
Every other chart is titled "Illustrative (not a book figure)". REINFORCE's high
variance and the reduced episode counts are documented under each chart, and the
continuing actor-critic is honestly described as an episodic stand-in for the
book's continuing formulation. Charts are inline in committed outputs: **no PNG
files, no `config/figure_settings.json` entries and no `scripts/figure_scale.py`
changes**. These notebooks are self-contained inline copies (no imports from
`chapter_13` or `rl_envs`) and are the authoritative learning artifacts;
`chapter_13/*.py` remain for the root test suite and may drift. Reruns are
seeded by the central `SEED / RUNS / STEPS / SCALE` block; book-scale run counts
are documented but capped. `bash scripts/run_notebooks.sh` re-executes **every**
notebook, so back up other chapters' outputs before `--inplace`. There is
deliberately no standalone `figures.ipynb`.

**Smoke Quick Start.**

```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

## Notebooks (Chapter 14)

Chapter 14 (book Ch. 14, "Psychology") follows the same self-contained
notebook pattern:

- `notebooks/environments/conditioning.ipynb` — inline CS/US trial structures,
  the presence and complete-serial-compound (CSC) representations, and seeded
  generators (`presence_trial`, `csc_trial`, `run_trial`, `train_presence`); one
  simulated conditioned-response trace. No book figure is owned here.
- `notebooks/chapter_14/conditioning_models.ipynb` — Algorithm 14.1
  (Rescorla–Wagner, Eqs. 14.1–14.3), 14.2 (TD conditioning model, Eqs.
  14.4–14.6) and 14.3 (Kamin blocking runner), each introduced by its verbatim
  numbered pseudocode and a plain-language explanation. Owns the chapter's
  simplified **Sutton & Barto (2nd ed.), Fig. 14.1** (acquisition + blocking)
  with explicit caveats, plus illustrative RW excitation and TD trial-trace
  charts. Theory-only topics stay descoped with a link to the chapter's Scope.
- `notebooks/chapter_14/comparison.ipynb` — RW vs TD acquisition curves and
  blocking vs control groups; every chart is labelled "Illustrative (not a
  book figure)". No book figure is owned here.
- `notebooks/chapter_14/legacy_tests/` — the archived `chapter_14/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** The printed book Fig. 14.1 is a
stimulus-representation schematic with no numeric axes; the inline chart keeps
the "Sutton & Barto (2nd ed.), Fig. 14.1" label attached to the chapter's
simplified `fig_14_conditioning_blocking.png` demonstration and is explicitly
an illustrative reconstruction, not a pixel-level reproduction. All behavioural
data in these notebooks are **simulated, not experimental**. Single-model
charts live beside their algorithm, cross-model/cross-group charts live in
`comparison.ipynb`, and every chart is rendered inline: **no PNG files, no
`config/figure_settings.json` entries and no `scripts/figure_scale.py`
changes**, so the audit above still applies only to `chapter_*/figures/` PNGs.
The notebooks are self-contained inline copies (no imports from `chapter_14`
or `rl_envs`) and are the authoritative learning artifacts; `chapter_14/*.py`
remain for the root test suite and may drift. There is deliberately no
standalone `figures.ipynb`. Re-execution is seeded by the central
`SEED / RUNS / STEPS / SCALE` block; `bash scripts/run_notebooks.sh` re-executes
**every** notebook, so back up other chapters' outputs before `--inplace`.

**Smoke Quick Start.**

```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

## Notebooks (Chapter 15)

Chapter 15 (book Ch. 15, "Neuroscience") follows the same self-contained
notebook pattern:

- `notebooks/environments/dopamine.ipynb` — the inline cue/reward trial
  sequence, ITI/CSC model state, `reward_indicators`, `cue_reward_trial`,
  `_run_and_summarize_trial` and `simulate_conditioning`; one seeded trial
  with its reward prediction error. No book figure is owned here.
- `notebooks/chapter_15/dopamine_models.ipynb` — Algorithm 15.1
  (`PhasicDopamineModel`, TD-error Eqs. 14.4–14.6) and Algorithm 15.2
  (`simulate_conditioning_trace`, acquisition/extinction/reacquisition), each
  preceded by its verbatim numbered pseudocode and a plain-language
  explanation. Owns the chapter's simplified **Sutton & Barto (2nd ed.),
  Fig. 15.5** (phasic dopamine / TD error) rendered inline under the model
  with biological-simplification caveats, plus an illustrative δ(t) heatmap,
  reward-time raster and conditioning trace. Theory-only topics stay descoped
  with a link to the chapter's Scope.
- `notebooks/chapter_15/comparison.ipynb` — TD-error traces for rewarded vs
  omitted-reward trials and for early vs late training; every chart is
  labelled "Illustrative (not a book figure)". No book figure is owned here.
- `notebooks/chapter_15/legacy_tests/` — the archived `chapter_15/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** The inline Fig. 15.5 panel keeps
the book label attached to the chapter's simplified
`fig_15_5_dopamine_td_error.png` demonstration and is an illustrative
reconstruction, not a pixel-level reproduction; the printed Fig. 15.5 is an
actor–critic ANN schematic with no numeric data. All behavioural data in
these notebooks are **toy simulations, not experimental neuroscience**.
Single-model and book-labelled charts live beside their algorithm, while
condition comparisons live in `comparison.ipynb`. Every chart is rendered
inline: **no PNG files, no `config/figure_settings.json` entries and no
`scripts/figure_scale.py` changes**, so the audit above still applies only to
`chapter_*/figures/` PNGs. The notebooks are self-contained inline copies (no
imports from `chapter_15` or `rl_envs`) and are the authoritative learning
artifacts; `chapter_15/*.py` remain for the root test suite and may drift.
There is deliberately no standalone `figures.ipynb`. Re-execution is seeded
by the central `SEED / RUNS / STEPS / SCALE` block with 20 states and 40–50
trials; `bash scripts/run_notebooks.sh` re-executes **every** notebook, so
back up other chapters' outputs before `--inplace`.

**Smoke Quick Start.**

```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

## Notebooks (Chapter 16)

Chapter 16 (book Ch. 16, "Applications and Case Studies") follows the same
self-contained notebook pattern:

- `notebooks/environments/applications.ipynb` — inline `InventoryEnv`,
  `QueueEnv` and Tic Tac Toe helpers; one seeded transition per task and an
  inline redraw of `fig_16_applications_demo` as the application overview.
  No numbered book figure is owned here.
- `notebooks/chapter_16/applications.ipynb` — Algorithms 16.1 (`sarsa_inventory`,
  greedy baseline) and 16.2 (`q_learning_queue`, `bellman_target`), each
  preceded by its verbatim numbered pseudocode and a plain-language
  explanation; Exercise 16.1 (TD-Gammon-*like* linear-value self-play) with the
  repo's **Sutton & Barto (2nd ed.), Fig. 16.1** rendered inline under the
  exercise with its "like" qualifier and seeded-results caveats; Exercise 16.2
  (UCT/MCTS on Tic Tac Toe). Also holds one illustrative inventory-cost trace
  and one queue waiting-time trace. Full TD-Gammon/checkers/Watson and the
  chapter's other survey applications remain explicitly descoped.
- `notebooks/chapter_16/comparison.ipynb` — learned inventory policy vs a
  greedy baseline, a queue service-speed sweep, and UCT/MCTS vs random play.
  Every chart is labelled "Illustrative (not a book figure)"; no book figure
  is owned here.
- `notebooks/chapter_16/legacy_tests/` — the archived `chapter_16/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** The inline Fig. 16.1 panel is an
illustrative redraw of the repository's simplified
`fig_16_1_td_gammon_learning.png` demonstration; the printed book Fig. 16.1 is
the TD-Gammon network schematic with no numeric axes. Single-application
charts stay beside their algorithm, condition comparisons live in
`comparison.ipynb`, and the application overview lives in the environment
notebook. Every chart is rendered inline: **no PNG files, no
`config/figure_settings.json` entries and no `scripts/figure_scale.py`
changes**, so the audit above still applies only to `chapter_*/figures/`
PNGs. The notebooks are self-contained inline copies (no imports from
`chapter_16` or `rl_envs`) and are the authoritative learning artifacts;
`chapter_16/*.py` remain for the root test suite and may drift. There is
deliberately no standalone `figures.ipynb`. Re-execution is seeded by the
central `SEED / RUNS / STEPS / SCALE` block and all reported numbers are
seeded demonstrations on this machine, not universal values. Because
`bash scripts/run_notebooks.sh` re-executes **every** notebook, back up other
chapters' outputs before `--inplace`.

**Smoke Quick Start.**

```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

## Notebooks (Chapter 17)

Chapter 17 (book Ch. 17, "Frontiers") surveys open problems and has only two
executable demonstrations: options / SMDP Q-learning (§17.2) and count-based
intrinsic motivation (§17.4). Its notebooks follow the same self-contained
pattern as the other migrated chapters:

- `notebooks/environments/frontiers_tasks.ipynb` — inline `_smdp_transition`,
  the four-room options/SMDP GridWorld and the novelty GridWorld with
  `_build_gridworld` / `_novelty_step_bonus`; one seeded transition per task
  and an inline redraw of `fig_17_frontiers_demo` as the overview. No numbered
  book figure is owned here.
- `notebooks/chapter_17/frontiers.ipynb` — Algorithm 17.1 (`smdp_q_learning`,
  `greedy_smdp_action`, `rollout_smdp`) and Algorithm 17.2 (`novelty_bonus`,
  `q_learning_novelty`), each preceded by its verbatim numbered pseudocode and
  a plain-language explanation; carries the Options (17.1) and Intrinsic
  Motivation (17.2) README explanations, an honest theory-only list, and an
  illustrative option-duration histogram and novelty visit-count heatmap.
- `notebooks/chapter_17/comparison.ipynb` — primitive-action Q-learning vs
  SMDP/option Q-learning (decisions, steps, reward) and novelty-bonus vs
  no-bonus baselines (coverage, reward, capped steps to goal). Ablations stay
  out of the algorithm notebook.
- `notebooks/chapter_17/legacy_tests/` — the archived `chapter_17/tests/`
  suite (reference only). The root `tests/` suite is unchanged.

**Figures, chart rule and source of truth.** Chapter 17 owns no numbered book
figure, so every chart is labelled **Illustrative (not a book figure)** with
seed-sensitivity and small-7x7-gridworld caveats in its title. Options and
novelty specifications are partial; general value functions, partial
observability, option discovery/critic methods, RND-style and model-based
curiosity remain explicitly descoped. Every chart is rendered inline: **no PNG
files, no `config/figure_settings.json` entries and no `scripts/figure_scale.py`
changes**, so the audit above still applies only to `chapter_*/figures/` PNGs.
The notebooks are self-contained inline copies (no imports from `chapter_17`
or `rl_envs`) and are the authoritative learning artifacts; `chapter_17/*.py`
remain for the root test suite and may drift. There is deliberately no
standalone `figures.ipynb`. Re-execution is seeded by the central
`SEED / RUNS / STEPS / SCALE` block; option durations and novelty counts are
seed-sensitive, so all reported numbers are demonstrations on this machine.
Because `bash scripts/run_notebooks.sh` re-executes **every** notebook, back up
other chapters' outputs before `--inplace`.

**Smoke Quick Start.**

```bash
bash scripts/run_notebooks.sh                  # non-destructive; temp outputs
bash scripts/run_notebooks.sh --inplace        # intentionally refresh outputs
python scripts/figure_scale.py --audit
python -m pytest tests/ -q
```

## Installation

Requires Python 3. Install dependencies from the repository root:

```bash
pip install numpy pytest ruff matplotlib jupyter nbconvert ipykernel
```

`jupyter`, `nbconvert` and `ipykernel` are needed for the notebook smoke checks in
the Notebooks sections above (Chapters 1–13).

To reproduce experiment/example demonstration plots, also install `matplotlib`:

```bash
pip install matplotlib
```

## Running tests and linting

Run commands from the repository root so `chapter_XX` packages import correctly.

Per-chapter tests:

```bash
python -m pytest chapter_XX/tests/ -v
```

Per-chapter lint (uses the tracked `ruff.toml`):

```bash
python -m ruff check chapter_XX/
```

Examples:

```bash
python -m pytest tests/ -v       # root suite (chapter_02/tests/ is now archived)
python -m pytest notebooks/chapter_04/legacy_tests/ -v  # archived reference tests
python -m pytest notebooks/chapter_05/legacy_tests/ -v  # archived reference tests
python -m pytest notebooks/chapter_06/legacy_tests/ -v  # archived reference tests
python -m pytest notebooks/chapter_08/legacy_tests/ -v  # archived reference tests
python -m pytest notebooks/chapter_13/legacy_tests/ -v  # archived reference tests
python -m ruff check chapter_02/
```

## Legal and attribution

- Repository code is original and released under the MIT License (see [license.md](license.md)).
- The original book PDF (`Barto_Sutton_Book.pdf`) is included verbatim under CC BY-NC-ND 2.0.
- Book-derived content, including the extracted chapter PDFs, is derived from Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed., and is licensed under CC BY-NC-ND 2.0 (see [credits.md](credits.md)).
- The chapter PDFs are git-ignored and intended for local/research use; they include a prepended credit page identifying the source book, authors, license, and source pages.
