---
name: Flag environments a random policy or every model already wins
kind: technique
attached_to:
  - {to: trivial-baseline-beside-skewed-scores, as: technique}
---
Flag an environment where a uniform-random policy wins at least 20% or models reach 90%, then remove help or cut the budget until it discriminates.

## Sources
- notes/items/arxiv-org-abs-2610-21244.md: the paper's harness difficulty check

## History
- 2026-11-16 b18: created from System1-Arena
