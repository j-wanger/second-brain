---
name: Estimate pass@k from N samples
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Draw N samples per problem and count c correct; report pass@k, the chance at least one of k samples is right, with the unbiased estimator 1 - C(N-c, k)/C(N, k), averaged over problems.

## Sources
- notes/items/arxiv-org-abs-2407-21787.md: Brown et al., Eq. 1, the Chen et al. estimator

## History
- 2026-11-16 b16: created from Large Language Monkeys
