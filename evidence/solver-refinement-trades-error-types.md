---
name: Refining tests against a solver's patch traded false negatives for false positives
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Refining tests against one blind solver's patch cut the false-negative rate by 32-34 points but raised the false-positive rate by 16-18 points.

## Sources
- notes/items/arxiv-org-abs-2611-02440.md: Sec. 4; correctness labels came from another LLM, not humans

## History
- 2026-11-16 b27: created from SessionFarmer
