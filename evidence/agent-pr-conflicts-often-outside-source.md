---
name: A third of conflicting agent PR pairs touched no source file
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
Two pairs held 1,140 of 1,646 conflicted files in a study of agent pull requests; by pair, 34% of conflicting pairs touched no source file, only manifests, lockfiles, changelogs, READMEs, CI config and agent instruction files.

## Sources
- notes/items/arxiv-org-abs-2607-04697.md: the note author's re-analysis of the replication data; without the two pairs source is 66% of 506 files, against the paper's 84.4%

## History
- 2026-11-16 b33: created from the agent pull-request conflict study
