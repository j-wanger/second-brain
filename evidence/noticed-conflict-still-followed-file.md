---
name: Naming the doc-code conflict did not stop following the doc
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: evidence+}
---
One agent named the conflict between its instruction file and the code in 79 of 80 runs, and still followed the stale file in 86.2% of choices.

## Sources
- notes/items/arxiv-org-abs-2610-30571.md: Claude Code runs, section 5
- sources/repos/WenJing95__stale-docs-data.md: per-run table: the reporting agent followed the file while reporting the conflict in 71 of 80 runs; the other agent reported it in 2 of 80; conflict labels from a blinded judge

## History
- 2026-11-16 b52: created from the stale instruction files paper
- 2026-11-17 b108: Sources line from the stale-docs data repo
