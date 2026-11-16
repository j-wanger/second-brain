---
name: After a removal, flag new uses of the removed thing at review time
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
After removing an API or pattern, add a review-time static check that flags any new use of it, so the removal cannot quietly come back.

## Sources
- notes/items/abseil-io-resources-swe-book-html-ch22-html.md: Google SWE book ch. 22, cleanup step of a large-scale change

## History
- 2026-11-16 b32: created from the Google SWE book ch. 22
