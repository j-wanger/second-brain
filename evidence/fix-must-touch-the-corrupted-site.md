---
name: A passing fix that misses the corrupted function fails
kind: technique
attached_to:
  - {to: flag-unrequested-changes, as: technique}
---
When grading a repair task with a known corrupted site, count a fix that makes the tests pass without touching that site as a failure, so a patch around the bug elsewhere cannot score.

## Sources
- notes/items/arxiv-org-abs-2506-00172.md: Breakpoint, stated as a block on reward hacking; its effect is unmeasured

## History
- 2026-11-16 b70: created from Breakpoint
