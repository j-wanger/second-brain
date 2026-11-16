---
name: Minimise a patch by removing units and re-running tests
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Remove whole repair attempts, then per-file groups, then single edits, one at a time in reverse order; keep a removal only if the tests still pass and the patch shrinks. Lines needed over lines changed measures slop.

## Sources
- notes/items/arxiv-org-abs-2607-18161.md: TRIM Algorithm 1; it removed as much as hunk-level Delta Debugging (32.9% vs 31.5%, p=0.50) with half the validations (2.6k vs 5.2k); removal is only as safe as the validating tests

## History
- 2026-11-16 b13: created from TRIM
