---
name: Hooks usually arrive months after a repo's first context file
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
In 80 of 96 repos with agent hooks, the hook arrived after the first context file, with a median gap of 96 days; half the hook files have one commit.

## Sources
- notes/items/arxiv-org-abs-2605-08435.md: the note's own count from the dataset's per-artifact git history; a common order, not a cause

## History
- 2026-11-17 b82: created from the coding-agent configuration dataset (arXiv 2605.08435)
