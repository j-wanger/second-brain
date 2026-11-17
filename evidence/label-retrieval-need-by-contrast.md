---
name: Label retrieval need by running with and without it
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
To train a retrieval trigger, complete each sampled blank twice, without and with retrieved context, and label it "retrieve" when the quality score rises at all.

## Sources
- notes/items/arxiv-org-abs-2403-10059.md: Section 3.3, Appendix D; edit similarity is lexical, blamed by the authors for poor function-level calibration

## History
- 2026-11-16 b58: created from Repoformer (selective retrieval for code completion)
