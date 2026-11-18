---
name: Leave output raw when compaction saves little
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep a tool result raw unless compaction saves enough: one compactor's generic fallback must save at least 120 characters and reach a ratio of 0.75 or lower.

## Sources
- notes/items/gh-vincentkoc-tokenjuice.md: tokenjuice src/core/integrations/rewrite-policy.ts; thresholds chosen, not tuned on tasks (unmeasured)
- sources/repos/vincentkoc__tokenjuice.md: rewrite-policy.ts: generic-weak-compaction below 120 saved characters or above a 0.75 ratio

## History
- 2026-11-17 b83: created from tokenjuice
- 2026-11-18 b162: Sources line from a second tokenjuice note; statement unchanged
