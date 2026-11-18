---
name: Truncation and compaction on different fullness measures left a dead zone
kind: finding
attached_to:
  - {to: one-fullness-measure-for-context-actions, as: evidence+}
---
When tool-output truncation and compaction read different fullness estimates, the compaction estimate under-counted: from about 80 to 100% full the model got truncated tool output but compaction never fired, and it flailed for about 20 turns until idle.

## Sources
- sources/repos/eous__turnstone-memory.md: collections/turnstone/project_cooperative_compaction.md; one observed incident, owner-recorded

## History
- 2026-11-17 f-b123: created (verifier b123, log 17167): the observed dead zone is a finding, moved from the idea's Implementations line
