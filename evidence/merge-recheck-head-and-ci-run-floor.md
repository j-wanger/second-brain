---
name: Before merging, recheck head and main and wait on the newest CI run
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Before merging, re-read that the head and main are unchanged since review, and wait on the newest CI run for that head commit, ignoring runs older than a recorded run id.

## Sources
- notes/items/gh-kkkkhazix-agent-autoloop.md: plugins/delivery/delivery.ts (fullCheck's after)

## History
- 2026-11-16 b37: created from agent-autoloop
