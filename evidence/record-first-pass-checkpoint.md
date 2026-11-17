---
name: Record the checkpoint where each check first passes
kind: technique
attached_to:
  - {to: count-feedback-rounds, as: technique}
---
Run the checks at every checkpoint and record the first checkpoint at which each passes, normalised by the number of checkpoints, plus any later regression, not only the final pass count.

## Sources
- notes/items/arxiv-org-abs-2609-32662.md: AsynCodeBench DRS; the analysis code is plain first-index scans over a JSONL of checkpoint results

## History
- 2026-11-16 b66: created from AsynCodeBench
