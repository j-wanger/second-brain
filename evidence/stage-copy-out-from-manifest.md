---
name: Materialize sandbox output from a checked manifest via staging
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Return sandbox output as a manifest the host validates: reject duplicates and any entry whose ancestor is not a directory, cap entries and bytes, stage with exclusive create, links last, and rename only into an absent target.

## Sources
- notes/items/gh-pi-pod-pipod.md: pipod's receive.ts, capped at 10,000 entries and 24 MB; the ancestor check blocks writing through a planted symlink; unmeasured

## History
- 2026-11-16 b23: created from pipod
