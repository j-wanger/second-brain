---
name: Compute a change view by building both revisions
kind: technique
attached_to:
  - {to: note-what-the-record-lacks, as: technique}
---
Show what changed between two revisions by checking each out into a worktree, building both, and matching nodes by stable ID, then by text similarity; no committed history of the derived view is needed.

## Sources
- notes/items/gh-strictdoc-project-strictdoc.md: features/diff_and_changelog, git_client.py and project_diff_analyzer.py

## History
- 2026-11-16 b38: created from StrictDoc
