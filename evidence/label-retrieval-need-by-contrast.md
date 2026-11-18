---
name: Label retrieval need by running with and without it
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
To train a retrieval trigger, complete each sampled blank twice, without and with retrieved context, and label it "retrieve" when the quality score rises at all.

## Sources
- notes/items/arxiv-org-abs-2403-10059.md: Section 3.3, Appendix D; edit similarity is lexical, blamed by the authors for poor function-level calibration
- sources/repos/amazon-science__Repoformer.md: preprocess_repoformer.py labels use_cfc when the edit-similarity gain exceeds a set threshold, and marks negative retrieval when it drops by more than 0.1

## History
- 2026-11-16 b58: created from Repoformer (selective retrieval for code completion)
- 2026-11-17 b113: Sources line from the Repoformer repository; statement unchanged
