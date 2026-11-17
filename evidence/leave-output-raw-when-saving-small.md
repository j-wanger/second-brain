---
name: Leave output raw when compaction saves little
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep a tool result raw unless compaction saves enough: one compactor's generic fallback must save at least 120 characters and reach a ratio of 0.75 or lower.

## Sources
- notes/items/gh-vincentkoc-tokenjuice.md: tokenjuice src/core/integrations/rewrite-policy.ts; thresholds chosen, not tuned on tasks (unmeasured)

## History
- 2026-11-17 b83: created from tokenjuice
