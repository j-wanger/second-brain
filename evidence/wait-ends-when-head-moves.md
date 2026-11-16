---
name: A wait ends as moved when the head it started on changes
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Bind a wait for CI and review to the head commit it started on, and end it early as "moved" if the head changes, so evidence is never judged for a commit the wait did not start on.

## Sources
- notes/items/gh-prime-radiant-inc-shepherd-pr.md: pr-settle.py's --head default and its moved exit

## History
- 2026-11-16 b38: created from shepherd-pr
