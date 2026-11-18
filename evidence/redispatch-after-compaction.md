---
name: Without progress on disk, sessions redid completed tasks after compaction
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Without progress kept on disk, real coding-agent sessions re-dispatched whole completed task sequences after compaction: 269 dispatches for about 22 tasks.

## Sources
- sources/repos/obra__superpowers.md: docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md; transcript mining of real local sessions, session count not stated

## History
- 2026-11-18 b145: created from the superpowers repo study
