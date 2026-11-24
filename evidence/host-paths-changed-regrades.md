---
name: Regrading archived runs on another host changed 14 of 308 grades
kind: finding
attached_to:
  - {to: regrade-from-recorded-artifacts, as: evidence-}
---
Regrading archived agent runs on another host changed the grade of 14 of 308 copied runs, because their build answers named absolute artifact paths; a fixed mount path inside the container removes that.

## Sources
- sources/repos/intel__dokimi.md: docs/repo-evaluation-contract.md; one repository; the regrade count after the fix is not reported

## History
- 2026-11-23 b179: created from dokimi note item 25 (measurement lens)
