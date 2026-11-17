---
name: Raw solved demos beat distilled memory on an ARC holdout
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
On a 50-task ARC holdout, zero-shot scored 0.386, pasted raw solved demos 0.704 to 0.766, the best distilled memory alone 0.460, and that memory plus raw demos 0.576.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: results/arc_200task-stream line A; gpt-5.4, n=10 samples per task, one 200-task training pool

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
