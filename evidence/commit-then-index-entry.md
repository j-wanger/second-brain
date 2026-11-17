---
name: A memory commit makes a real git commit, then appends a short index entry
kind: technique
attached_to:
  - {to: note-what-the-record-lacks, as: technique}
---
A memory-commit command runs a real git commit, then appends one short entry to an index file: id, short hash, intent, an optional decision note, branch and date. Detail stays in git.

## Sources
- sources/repos/ImprintLab__git-context-controller.md: scripts/gcc_commit.sh (unmeasured)

## History
- 2026-11-17 b95: created from the git-context-controller repo study
