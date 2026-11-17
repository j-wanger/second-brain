---
name: Parallel update proposals read one snapshot; only a reducer's output is applied
kind: technique
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: technique}
---
Run update proposals for groups of lessons in parallel against one snapshot of the shared context; one reducer merges overlapping proposals, drops covered ones, and only its output is applied, so group order cannot change the result.

## Sources
- sources/repos/ace-agent__ace.md: ace/ace_batch.py, square root of the reflection count as the group count; API-error samples excluded from updates (unmeasured)

## History
- 2026-11-17 b110: created from the ACE repo study
