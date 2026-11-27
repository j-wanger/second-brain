---
name: Place handoff points at observable events
kind: technique
attached_to:
  - {to: score-resumption-after-handoff, as: technique}
---
Choose handoff points from observable events relevant to the continuity being tested, such as a source edit, validation result or attempted repair. Do not choose using a later gold patch or outcome unavailable then.

## Sources
- notes/items/arxiv-org-abs-2606-02875.md: Handoff Debt CHECKPOINT_KINDS in src/handoff_debt/experiments.py; 181 points in the main study
- sources/repos/anjilab__agent-handoff-debt.md: tracing/checkpoints/lifecycle.py detects the lifecycle states from per-event git diffs

## History
- 2026-11-16 b51: created from Handoff Debt
- 2026-11-17 b113: Sources line from the Handoff Debt repository; statement unchanged
- 2026-11-27 evaluation closeout: statement revised per evaluation/9 (sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md; review/evaluation-9-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
