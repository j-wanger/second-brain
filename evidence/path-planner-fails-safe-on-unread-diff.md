---
name: Run costly CI legs by changed paths, and run them when the diff fails
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A change-based CI planner runs costly legs on a pull request only when matching paths change or a label asks, always on main, and treats an unreadable diff as a reason to run required jobs, not skip them.

## Sources
- notes/items/gh-astral-sh-uv-blob-main-github-workflows-setup-dev-drive-ps1.md: uv's plan.yml; a comment guards a git diff failure inside a substitution that would hide its exit status and let required jobs be skipped

## History
- 2026-11-17 b77: created from uv's setup-dev-drive script
