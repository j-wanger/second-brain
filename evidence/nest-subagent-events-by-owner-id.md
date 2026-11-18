---
name: Nest sub-agent activity under its parent by an explicit owner ID
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Nest a sub-agent's events under the parent's task call by an explicit owner ID, not by timing, since parallel tasks interleave and a resumed task may reuse a child session; an event with no matching task stays top-level.

## Sources
- sources/repos/open-inspect__background-agents.md: docs/plans/task-activity-nesting.md (unmeasured)

## History
- 2026-11-18 f-b146: created from the Open-Inspect repo study, extraction item 24, which got no outcome in b146 (verifier b146, missed twice)
