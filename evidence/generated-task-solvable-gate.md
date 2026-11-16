---
name: Admit a generated eval item only if an agent derives its answer
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Admit a generated eval datapoint only if a generator agent with the same prompt and tools completes a trace deriving the ground truth; a human then checks the question is well posed.

## Sources
- notes/items/arxiv-org-abs-2610-31972.md: Sec. 2.3; the same pipeline reruns to regenerate a stale benchmark, not evaluated for drift

## History
- 2026-11-16 b19: created from the reproducible offline eval paper
