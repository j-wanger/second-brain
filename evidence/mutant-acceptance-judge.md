---
merged_into: deterministic-mutant-acceptance
name: Accept a mutant only if it applies, compiles and trips a target test
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Apply the reference code and tests, then the candidate mutant; accept it only if it stays in allowed files, applies, compiles, and fails at least one fail-to-pass test.

## Sources
- notes/items/arxiv-org-abs-2605-22175.md: SWE-Mutation framework/mutation.py _apply_candidate

## History
- 2026-11-16 b26: created from SWE-Mutation
- 2026-11-16 m-b23: merged into deterministic-mutant-acceptance (same SWE-Mutation acceptance judge, already created by b25 from the ACL note of the same paper)
