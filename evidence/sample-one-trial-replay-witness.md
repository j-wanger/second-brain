---
name: Audit one sampled pass per task and replay its witnesses on the rest
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Once per task, add tests for uncovered requirements; deeply audit one randomly sampled passing trial; replay any new witness on every other trial of the task, so each distinct defect is paid for once.

## Sources
- notes/items/arxiv-org-abs-2610-10619.md: Algorithm 1; $4,037, 84.6% cheaper than per-trial audit, 72.4% recall and 49.2% precision against it (Table 3); sharing witnesses without re-judging amplified noise from ambiguous prompts

## History
- 2026-11-16 b27: created from TestJack
- 2026-11-16 f-b27: re-attached from cost-beside-accuracy to measure-checker-on-a-panel (verifier b27, log 3444): sampling one pass and replaying its witness is a cheaper way to audit passing patches, not a way to report cost beside accuracy
