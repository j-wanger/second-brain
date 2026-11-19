---
name: Leave output raw when compaction saves little
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Keep a tool result raw unless compaction saves enough: one compactor's generic fallback must save at least 120 characters and reach a ratio of 0.75 or lower.

## Sources
- notes/items/gh-vincentkoc-tokenjuice.md: tokenjuice src/core/integrations/rewrite-policy.ts; thresholds chosen, not tuned on tasks (unmeasured)

## History
- 2026-11-17 b83: created from tokenjuice
- 2026-11-18 b162: Sources line from a second tokenjuice note; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21509): sources/repos/vincentkoc__tokenjuice.md line removed: the item was created from this repository's rewrite-policy.ts with the same thresholds; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
