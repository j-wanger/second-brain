---
name: Score the stated task and unnamed defects as two rates
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Report the resolve rate on the task's own tests and, separately, a rate that also requires a later fix's held-out tests to pass, so avoiding unnamed defects is not hidden in one number.

## Sources
- notes/items/arxiv-org-abs-2611-01181.md: section 4.1; the second rate does not penalise needless defensive code

## History
- 2026-11-16 b52: created from Foresight-SWE
