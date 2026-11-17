---
name: Fail a property run when too many inputs are skipped
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Count generated inputs a precondition skips, and fail the run once skips pass a cap set as a multiple of the run count, so a property that checks almost nothing does not pass.

## Sources
- notes/items/gh-dubzzz-fast-check.md: fc.pre marks a run skipped; maxSkipsPerRun * numRuns caps skips

## History
- 2026-11-16 b57: created from fast-check
