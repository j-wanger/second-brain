---
name: Merge sampled reviews, keeping any concern one draft raised
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
---
Shuffle several draft reviews of the same change, strip their reasoning blocks, and have an aggregator merge them into 0-3 deduplicated issues, keeping a credible concern even if only one draft raised it.

## Sources
- sources/repos/ZZR0__SWRench.md: npr_review.py aggregator prompt; its measured gain is merged-review-runs-raised-f1, from the paper

## History
- 2026-11-17 b109: created from the SWRBench repo study
