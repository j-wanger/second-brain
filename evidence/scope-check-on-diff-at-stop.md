---
name: Check edit scope on the diff at the stop gate
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Check which files a change touched by listing the diff's file names against a protected list at a stop or land gate, which sees every write including shell writes, rather than relying on an advisory tool-level path guard.

## Sources
- notes/items/arxiv-org-abs-2611-01265.md: git diff --name-only base..tip against a fixed list (the note's inferred application)
- sources/repos/astral-sh__uv.md: after a fix agent runs, the workflow rejects the result unless the diff touches only production source and the existing regression test, changes both, spans at most 50 files and has no symlinks or submodules; unmeasured

## History
- 2026-11-16 b52: created from the boundary-contracts pilot
- 2026-11-17 b115: Sources line from the uv repo study; statement unchanged
