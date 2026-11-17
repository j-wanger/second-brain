---
name: Measure the real-conflict rate before building a merge queue
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Before building a merge queue, record two fields per land: hours since the branch's base, and whether CI on the merge went red while both parents were green. That count is the real-conflict rate.

## Sources
- notes/items/doi-org-10-1145-3302424-3303970.md: the note's proposal, copying the paper's Figures 1 and 2

## History
- 2026-11-16 b44: created from the SubmitQueue paper (Keeping Master Green at Scale); measures semantic conflicts that a textual replay cannot see
