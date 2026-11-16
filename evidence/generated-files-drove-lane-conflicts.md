---
name: Committed generated docs and shared ledgers caused most parallel-lane conflicts
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
  - {to: note-what-the-record-lacks, as: evidence+}
---
In one repository with parallel agent lanes, 90 of 143 merges conflicted; 73 of 90 touched two committed generated docs, 32 conflicted only on those, and 18 touched any code or test file.

## Sources
- notes/items/arxiv-org-abs-2607-04697.md: the note author's git merge-tree replay of every merge since a cut date; one repository, textual conflicts only
- notes/items/arxiv-org-abs-2607-04697.md: same replay: counts of conflicts touching the two generated files and any code or test file

## History
- 2026-11-16 b33: created from the agent pull-request conflict study
- 2026-11-16 b33: second Sources line from the same replay, for the per-file counts
