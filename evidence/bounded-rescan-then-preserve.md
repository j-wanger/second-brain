---
name: Rescan a fixed number of times, then preserve and report
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When state an automated action needs may not be visible yet, rescan a fixed number of times (three scans, two seconds apart); if it is still missing, take no destructive action, preserve everything and report why.

## Sources
- sources/repos/BretFisher__agent-concurrency.md: src/prune.ts looks for the replacement run on the top commit; a later event can retry

## History
- 2026-11-17 b90: created from the agent-concurrency repo
