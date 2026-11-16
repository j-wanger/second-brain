---
name: Assert an injected side call left the workspace unchanged
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Snapshot the workspace before and after any injected side call, such as a planner, and assert it left the workspace unchanged.

## Sources
- notes/items/arxiv-org-abs-2610-35992.md: runner check around the planner call

## History
- 2026-11-16 b19: created from the guidance-timing audit
