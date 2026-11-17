---
name: A review-fix loop ends on a clean round, an idle fixer or a cap, and reports what stays open
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Stop a review-and-fix loop on a clean round, a fixer that fixed nothing, or a turn cap; the fixer may decline a finding with a reason, and open findings carry forward with that reason into the report, never dropped.

## Sources
- notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md: orca/review/ReviewLoop.scala; whole-change loop capped at 5 fix turns
- notes/items/gh-google-elephant-goldfish-model.md: a fix does not settle a finding, only a contest or accepted risk; a clean round has no unsettled Blocker or Major; two clean rounds converge, cap 5, then one question to the user (unmeasured)

## History
- 2026-11-16 b41: created from the Orca reviewer-gates post
- 2026-11-17 b68: Sources line from Elephant-Goldfish Model
