---
name: Accept a passing rerun as a flake only if it ran what failed
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Accept a passing rerun as a flake only if its record exists, holds the same file list and completeness flag, and every file that failed before now reads PASS, not SKIP.

## Sources
- notes/items/arxiv-org-abs-2509-14347.md: the note's design over its runner's per-leg records; untested

## History
- 2026-11-16 b41: created from the silent CI failures study
