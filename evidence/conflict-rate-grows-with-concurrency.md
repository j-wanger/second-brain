---
name: Real conflicts grew with concurrent changes and with staleness
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
Two concurrent changes in one area had a 5% real-conflict rate and sixteen had 40%; changes only one to ten hours stale still broke main 10 to 20% of the time.

## Sources
- notes/items/doi-org-10-1145-3302424-3303970.md: Figures 1 and 2; measured at hundreds of changes an hour

## History
- 2026-11-16 b44: created from the SubmitQueue paper (Keeping Master Green at Scale); measured conflict rates for parallel changes
