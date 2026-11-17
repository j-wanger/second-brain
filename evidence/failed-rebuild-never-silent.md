---
name: A failed rebuild is shown, never passed silently
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a branch rebuild fails, the bot never proceeds silently: under 2 hours old it errors and opens no pull request; older, it opens one with an error comment and status.

## Sources
- notes/items/gh-renovatebot-renovate.md: Renovate branch processing; unmeasured

## History
- 2026-11-16 b47: created from the Renovate rebaseWhen study
