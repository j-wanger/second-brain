---
name: Half of worker agents stopped exactly at the step budget
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
  - {to: size-the-step-cap, as: evidence+}
---
51% of 554 worker agents stopped exactly at the step budget, one of the losses measured between a tool producing output and the final answer.

## Sources
- notes/items/arxiv-org-abs-2610-36114.md: Sec. II, Table I (S2 deliver to act)

## History
- 2026-11-16 b19: created from the tool-output delivery-loss paper
- 2026-11-19 b168: attached to size-the-step-cap as evidence+ (promotion pass): half the workers stopped exactly at the step budget
