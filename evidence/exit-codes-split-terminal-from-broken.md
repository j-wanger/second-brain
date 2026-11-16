---
name: Separate exit codes for act-now, timeout and usage error
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Give a waiting tool distinct exit codes: settled, a terminal state that needs action now (failed, moved, blocked, closed), a timeout or operational failure, and a usage error, so a caller never confuses broken with done.

## Sources
- notes/items/gh-prime-radiant-inc-shepherd-pr.md: exits 0, 3, 1 and 2 in pr-settle.py

## History
- 2026-11-16 b38: created from shepherd-pr
