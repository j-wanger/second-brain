---
name: Place handoff points at observable events
kind: technique
attached_to:
  - {to: score-resumption-after-handoff, as: technique}
---
Pick handoff points from observable events in the run, not from the gold patch: after the first source edit, after the first validation result, and after the first edit following a failure.

## Sources
- notes/items/arxiv-org-abs-2606-02875.md: Handoff Debt CHECKPOINT_KINDS in src/handoff_debt/experiments.py; 181 points in the main study
- sources/repos/anjilab__agent-handoff-debt.md: tracing/checkpoints/lifecycle.py detects the lifecycle states from per-event git diffs

## History
- 2026-11-16 b51: created from Handoff Debt
- 2026-11-17 b113: Sources line from the Handoff Debt repository; statement unchanged
