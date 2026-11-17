---
name: Key each evaluation by a hash of the candidate and reuse it
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Store each evaluation under a content hash of the candidate and read it before re-running, so identical variants are scored once and a re-run can be checked against the stored result.

## Sources
- notes/items/arxiv-org-abs-2506-02049.md: EvoGit stores eval results as git notes keyed by commit hash and skips re-evaluation when a note exists

## History
- 2026-11-17 b76: created from EvoGit
