---
name: Five tests before moving a rule into a deterministic gate
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Move a rule into a deterministic gate only when the action is structured, the tool would accept it silently, the rule is decidable from state, the outcome is checked later, and the failure has actually happened.

## Sources
- notes/items/arxiv-org-abs-2607-07405.md: adapted by the note author from section 2.3
- notes/items/simonwillison-net-2026-oct-13-geoffrey-huntley.md: each hook is code to maintain and a regex over a diff gives false hits on comments and strings, so add one only for a failure that happened

## History
- 2026-11-16 b33: created from Reason Less, Verify More
- 2026-11-16 b61: Sources line added from Willison's quote of Geoffrey Huntley
