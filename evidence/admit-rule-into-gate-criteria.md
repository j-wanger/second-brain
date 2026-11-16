---
name: Five tests before moving a rule into a deterministic gate
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Move a rule into a deterministic gate only when the action is structured, the tool would accept it silently, the rule is decidable from state, the outcome is checked later, and the failure has actually happened.

## Sources
- notes/items/arxiv-org-abs-2607-07405.md: adapted by the note author from section 2.3

## History
- 2026-11-16 b33: created from Reason Less, Verify More
