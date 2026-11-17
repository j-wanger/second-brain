---
name: Recompute each merge's control from platform records
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
  - {to: grade-by-world-evidence, as: technique}
---
Per merge, require an approved non-author review whose commit equals the merged head, submitted before the merge, latest and not dismissed, and the latest required-check run on that head started and succeeded before the merge.

## Sources
- notes/items/arxiv-org-abs-2610-28683.md: Algorithm 1, about a thousand read-only API calls for 786 merges

## History
- 2026-11-16 b43: created from the merge-gate evidence case study (Who Approved This?)
