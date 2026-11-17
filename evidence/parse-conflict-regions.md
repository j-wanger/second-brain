---
name: Label merge conflicts by parsing their marker regions
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Label a change's conflicts by merging it without committing, listing unresolved files, and parsing the conflict markers into regions, each with its line spans, a hash of each side and the last commit touching the file on each side.

## Sources
- notes/items/arxiv-org-abs-2604-03551.md: AgenticFlict, Algorithm 1 (git merge --no-commit --no-ff, git diff --name-only --diff-filter=U); failed fetches are recorded with status codes rather than dropped

## History
- 2026-11-17 b83: created from AgenticFlict
