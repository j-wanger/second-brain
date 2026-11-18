---
name: Shrink a skill description while a router still picks it
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Remove description clauses by delta debugging while a simulated router still picks the skill from a pool of the target, its nearest neighbours by TF-IDF and one made-up shadow skill; confirm with a real trigger check.

## Sources
- notes/items/arxiv-org-abs-2603-29919.md: SkillReducer Sec. IV-A, stage 1

## History
- 2026-11-16 b32: created from SkillReducer
