---
name: Shrinking or pruning the item set raised variance and moved the mean
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
  - {to: subset-stratified-by-past-outcome, as: evidence-}
---
100-item subsets chosen by item response theory raised seed variance two to ten times (HellaSwag 0.21 to 2.06) and drifted means; pruning low-discrimination items cut standard error only slightly and shifted the mean.

## Sources
- notes/items/arxiv-org-abs-2406-10229.md: Madaan et al., sections 4 and 5; an item that separates weak models often fails to separate strong ones; the note keeps the item set fixed, even items every variant passes (unmeasured)
- conflicts with: hundred-anchor-items-two-percent-error

## History
- 2026-11-16 b16: created from the benchmark-variance study
- 2026-11-17 b78: conflicts line added for hundred-anchor-items-two-percent-error (tinyBenchmarks)
- 2026-11-17 f-b78: also attached as evidence- to anchor-subset-predicts-full-eval (verifier b78, log 11972): subsets raised variance and drifted means
