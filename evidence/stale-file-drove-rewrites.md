---
name: A stale instruction file drove rewrites of working code
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: evidence+}
---
Following a stale instruction file, one agent rewrote working code in 20 of 80 runs, and the original tests failed in 17 of those.

## Sources
- notes/items/arxiv-org-abs-2610-30571.md: Codex runs; a rewrite is 20 or more lines removed from existing files
- sources/repos/WenJing95__stale-docs-data.md: more_numbers.py; median 198 lines removed from a median of 9 files; with the sentence, no rewrites

## History
- 2026-11-16 b52: created from the stale instruction files paper
- 2026-11-17 b108: Sources line from the stale-docs data repo
