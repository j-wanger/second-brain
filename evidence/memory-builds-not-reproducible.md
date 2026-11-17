---
name: Rebuilding the same memory gave very different scores
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Rebuilding the same memory from the same AppWorld stream and config gave 22 against 46 at N100, and an ALFWorld rebuild at temperature 0 gave 38 against 19, so only within-build trends were readable.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: appworld stream-design analysis and alfworld summary; gpt-5.4-mini, two builds per comparison

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
