---
name: Only a fixture withholding context caught a post-compaction defect
kind: finding
attached_to:
  - {to: test-under-users-conditions, as: evidence+}
---
A defect that appears only after context compaction passed the full-skill eval in both pre- and post-fix arms; only a fixture handing the agent just the reference that survives compaction told the fix apart.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: one defect, trial counts not given; a full-context agent finds the rule mentioned anywhere and honours it

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
