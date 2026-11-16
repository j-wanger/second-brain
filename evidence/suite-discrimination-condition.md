---
name: Pass-count ranking holds only if tests discriminate on balance
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Summarise a generated suite's discriminating power as mu = p_u(1 - p01) - (1 - p_u)p00: test correctness rate times kill rate, minus wrong code passing wrong tests. Ranking candidates by pass count converges only when mu > 0.

## Sources
- notes/items/arxiv-org-abs-2506-03136.md: CURE Theorem 3.1, a proof, not a measurement; a larger mu needs fewer tests

## History
- 2026-11-16 b26: created from CURE
