---
name: In one rule set, few rulings were a pattern on one tool call
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
---
In one agent rule set, about four of 34 rulings were a pattern on a single tool call's text; the rest needed state such as role, branch or open work lanes, so a pattern rules engine could not hold them.

## Sources
- notes/items/gh-anthropics-claude-plugins-official-tree-main-plugins-hookify.md: inferred from a quick read of one rule set by the note author

## History
- 2026-11-16 b66: created from the hookify repo study
- 2026-11-17 f-b66: moved from fixed-boundary-over-approvals to enforce-advice-at-action-points as a limit on per-call pattern checks, beside guardable-when-one-call-shows-the-break (verifier b66, log 10181)
