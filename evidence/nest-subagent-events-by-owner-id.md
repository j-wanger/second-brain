---
name: Nest sub-agent activity under its parent by an explicit owner ID
status: dropped
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Nest a sub-agent's events under the parent's task call by an explicit owner ID, not by timing, since parallel tasks interleave and a resumed task may reuse a child session; an event with no matching task stays top-level.

## Sources
- sources/repos/open-inspect__background-agents.md: docs/plans/task-activity-nesting.md (unmeasured)

## History
- 2026-11-18 f-b146: created from the Open-Inspect repo study, extraction item 24, which got no outcome in b146 (verifier b146, missed twice)
- 2026-11-18 f-fix-b147: dropped (verifier fix-b147, log 20142): link-child-traces-by-named-id already holds linking sub-agent records by a named id, never by position or time; the open-inspect source is now a Sources line there instead of a rival technique
