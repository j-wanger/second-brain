---
name: Plain argmax beat a structured deployment gate
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence-}
---
Over 77 groups, plain greedy argmax selection beat a structured deployment gate, 47 to 37.

## Sources
- notes/items/arxiv-org-abs-2611-01135.md: Sec. 7 extension; the released gate script has no paired non-inferiority test, only argmax with a simplicity tie-break, so the gate tested does less than the paper says

## History
- 2026-11-16 b19: created from the prompt-search null-result paper
