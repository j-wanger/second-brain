---
name: A model judge gating repair patches rejected many acceptable ones
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On a human-labelled set, a few-shot model judge gating repair patches flagged 11 of 57 acceptable patches as unacceptable; its precision on the unacceptable class was 0.286 in the table, against 0.86 claimed in the text.

## Sources
- notes/items/arxiv-org-abs-2507-18755.md: Table IV; text and table disagree

## History
- 2026-11-16 b50: created from Meta's agentic program repair paper
