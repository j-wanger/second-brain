---
name: Giving a run monitor the task spec raised its recall
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
In a controlled ablation, giving a run-prefix monitor the task spec raised recall 10.6 points (18.2% to 28.8%), mostly on spec-relative failures (spec neglect 3% to 22%), not environment errors (38% to 42%); precision fell 82.0% to 71.9%.

## Sources
- notes/items/arxiv-org-abs-2607-09510.md: Failure as a Process, docs/oracle_VARIANTS.md
- sources/repos/xz-Sean__cli_trajectory_analysis.md: the repo's docs/oracle_VARIANTS.md per-trigger table; Sonnet 4.6, temperature 0, one run

## History
- 2026-11-16 b51: created from Failure as a Process
- 2026-11-18 b164: Sources line from the replication package; statement adds its per-trigger split and precision cost, a limit on where the spec helps
