---
name: More sequential selection rounds widened the validation-to-test gap
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
Single-mutation prompt search scored higher on validation but lower on test than a batched 2x4 search: its validation-to-test gap was 9 points against 2, consistent with more adaptive rounds overfitting the validation set.

## Sources
- notes/items/arxiv-org-abs-2610-36774.md: Section 4.3, LiveBench-Math; one run per setting, no error bars

## History
- 2026-11-16 b27: created from the batched GEPA paper
