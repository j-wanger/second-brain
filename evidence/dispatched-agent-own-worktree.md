---
name: A dispatched agent works in its own worktree and never pushes main or merges
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Move a dispatched agent into its own worktree before its first edit; when finished it commits, pushes its branch and may open a draft pull request, but never pushes main or merges.

## Sources
- notes/items/code-claude-com-docs-en-agent-view.md: default behaviour; the user's own git instructions override it

## History
- 2026-11-16 b43: created from the Claude Code agent view docs
