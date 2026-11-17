---
name: Keep typed links between skills and update the neighbours of a changed one
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Record typed edges between skills (dependency, co-usage, conflict); when a skill changes, check its graph neighbours and similar skills found by metadata, and write extra proposals to keep them consistent.

## Sources
- notes/items/arxiv-org-abs-2608-06153.md: GSE Skill Relation Graph, section 3.2.2; edges judged by a model with no ground truth

## History
- 2026-11-16 b56: created from GSE
