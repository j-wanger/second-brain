---
name: Estimate pass@k from N samples
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Draw N samples per problem and count c correct; report pass@k, the chance at least one of k samples is right, with the unbiased estimator 1 - C(N-c, k)/C(N, k), averaged over problems.

## Sources
- notes/items/arxiv-org-abs-2407-21787.md: Brown et al., Eq. 1, the Chen et al. estimator
- sources/repos/LiveCodeBench__LiveCodeBench.md: LiveCodeBench pass_k_utils.py, the same estimator; a sample counts correct only if every test passes

## History
- 2026-11-16 b16: created from Large Language Monkeys
- 2026-11-17 b98: Sources line from the LiveCodeBench repo study
