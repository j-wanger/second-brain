---
name: Self-review of its own patch lowered an agent's pass rate
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
On SWE-bench Verified, Self-Refine, where the model reviews its own patch, lowered Pass@1 by 1.4 and 1.8 points, while an outside evidence gate raised it.

## Sources
- notes/items/arxiv-org-abs-2607-28815.md: ECLoop baseline comparison, one run per configuration

## History
- 2026-11-16 b13: created from ECLoop
