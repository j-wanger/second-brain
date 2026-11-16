---
name: A review-fix loop ends on a clean round, an idle fixer or a cap, and reports what stays open
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Stop a review-and-fix loop on a clean round, a fixer that fixed nothing, or a turn cap; the fixer may decline a finding with a reason, and open findings carry forward with that reason into the report, never dropped.

## Sources
- notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md: orca/review/ReviewLoop.scala; whole-change loop capped at 5 fix turns

## History
- 2026-11-16 b41: created from the Orca reviewer-gates post
