---
name: Giving a run monitor the task spec raised its recall
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
In a controlled ablation, giving a run-prefix monitor the task spec raised its recall by 10.6 points.

## Sources
- notes/items/arxiv-org-abs-2607-09510.md: Failure as a Process, docs/oracle_VARIANTS.md

## History
- 2026-11-16 b51: created from Failure as a Process
- 2026-11-18 b164: Sources line from the replication package; statement adds its per-trigger split and precision cost, a limit on where the spec helps
- 2026-11-18 f-b164: replication-package Sources line removed and statement restored to its b51 wording (verifier b164, log 21702): a paper and its own repo are one source, and the paper note already cites this docs/oracle_VARIANTS.md; the per-trigger split moved to spec-helped-monitor-only-on-spec-relative-failures
