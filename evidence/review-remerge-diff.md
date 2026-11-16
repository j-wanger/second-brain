---
name: Show the reviewer a remerge diff
kind: technique
attached_to:
  - {to: review-only-the-anomalies, as: technique}
---
Show a reviewer the branch through a remerge diff, which drops clean merges from main but keeps conflict resolutions, so review lands on the parts a person or agent actually decided.

## Sources
- notes/items/gh-kkkkhazix-agent-autoloop.md: git log head --not main --remerge-diff in plugins/delivery/delivery.ts

## History
- 2026-11-16 b37: created from agent-autoloop
