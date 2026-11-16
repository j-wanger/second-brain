---
name: Scrub the answer from git history before each cell, abort if dirty
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Before each cell, remove the fix commits from git history, prune unreachable objects and check the object set; a dirty scrub aborts the cell before the agent runs.

## Sources
- notes/items/arxiv-org-abs-2606-22417.md: section 5, git gc --prune=now

## History
- 2026-11-16 b17: created from Code Isn't Memory
