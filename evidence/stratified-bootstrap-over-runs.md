---
name: Bootstrap runs within each task, keeping every task
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For an interval on an aggregate score, resample runs with replacement inside each task, so every bootstrap sample keeps all tasks. Resampling tasks too answers a different question: how much the result depends on which tasks were chosen.

## Sources
- notes/items/arxiv-org-abs-2108-13264.md: rliable's StratifiedBootstrap, 50,000 replicates by default; the note warns a task bootstrap over very few tasks gives useless intervals, and keeps the bootstrap for reporting, with an exact paired sign test for selection on paired binary cells
- notes/items/gh-google-research-rliable.md: StratifiedBootstrap draws runs per task column; task_bootstrap=True also resamples tasks; the note keeps an exact sign test for selection
- notes/items/gh-metr-eval-analysis-public.md: with only 3 top-level modules, fix them as strata and resample within each (inferred)
- sources/repos/SprocketLab__librarydesignbench.md: uncertainty.py treats each task as a fixed stratum and each library run as a replicate, so the interval covers reruns of this benchmark, not new tasks

## History
- 2026-11-16 b15: created from Deep RL at the Edge of the Statistical Precipice
- 2026-11-17 b68: Sources line from the rliable repo
- 2026-11-17 b68: Sources line from METR eval-analysis-public
- 2026-11-17 b105: Sources line from the LibraryDesignBench repo study
- 2026-11-17 f-b106: Sources line from the S1-Arena repo study, split off rescore-on-common-answered-subset (verifier b106, log 15195)
- 2026-11-17 f-fix-b107: S1-Arena Sources line removed (verifier fix-b107, log 15724): it resamples items, not repeated runs, which this technique names as a different question; held as an Implementations line on small-gaps-need-intervals; earlier History line kept
- 2026-11-18 b153: Sources line from the agentstats repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20367): a second study of one repository is not a second source (verifier precedent, f-b144); the store already holds this repository's estimand split from notes/items/gh-rohithreddybc-agentstats.md on holdout-matches-the-claim, and the fixed_tasks scheme itself is now the separate technique residual-bootstrap-within-cell; rohithreddybc__agentstats line removed; statement unchanged
