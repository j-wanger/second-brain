---
name: Keep a synthetic bug only if it flips a passing test
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Apply each candidate bug, run the suite under a time cap, diff the result against a clean reference run, and keep the bug only if at least one test goes from pass to fail.

## Sources
- notes/items/arxiv-org-abs-2504-21798.md: SWE-smith harness/valid.py, two-minute cap; no equivalent-mutant step beyond discarding bugs that break nothing

## History
- 2026-11-16 b25: created from SWE-smith
