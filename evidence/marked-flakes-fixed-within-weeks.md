---
name: Six evidence-marked flaky tests were fixed in source within weeks
kind: finding
attached_to:
  - {to: fix-the-flaky-head, as: evidence+}
---
Six tests marked flaky on counted evidence were all fixed in source and unmarked in the fix commit within 6 to 33 days, with no recurrence in reports for 41 to 68 days afterwards.

## Sources
- notes/items/gh-nodejs-node-pull-65562.md: the note author's count from commit history; one PR; reports print only failures hitting two or more PRs; older marks in the same files rotted

## History
- 2026-11-16 b46: created from Node PR 65562
