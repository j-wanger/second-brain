---
name: Keep only post-cutoff tasks and drop tasks whose text holds the fix
aliases: [contamination filter]
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Build the test set only from tasks dated after the models' training cutoffs, and remove by hand any task whose text contains the fix.

## Sources
- notes/items/arxiv-org-abs-2410-06992.md: SWE-Bench+ Section 3, 548 instances; the note argues a post-cutoff date is not proof of no contamination (inferred)

## History
- 2026-11-16 b9: created from SWE-Bench+
