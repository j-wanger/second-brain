---
name: Changes that passed alone broke main together; main was green half the time
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
  - {to: bind-check-to-hash, as: evidence+}
---
Before a merge queue that checks each change on top of those ahead of it, one large iOS main branch was green 52% of one week: changes passed alone but broke main together.

## Sources
- notes/items/doi-org-10-1145-3302424-3303970.md: Section 8.5; one week, one repository at hundreds of changes an hour

## History
- 2026-11-16 b44: created from the SubmitQueue paper (Keeping Master Green at Scale); a check on each branch alone did not hold for the merged state
