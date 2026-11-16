---
name: Judge CI on the newest run of each check only
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
When judging a change's CI, keep only the newest entry per check name, by run id and then start time, so a superseded cancelled run does not count.

## Sources
- notes/items/gh-prime-radiant-inc-shepherd-pr.md: latest_entries in pr-settle.py

## History
- 2026-11-16 b38: created from shepherd-pr
