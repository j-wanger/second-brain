---
name: Choose how many items to keep from their redundancy
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Keep all items when there are 8 or fewer; keep one per group when simhash finds 3 or fewer groups; otherwise cut at the knee of the unique-bigram curve, raising the count 20% when the kept subset is too redundant.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: adaptive_sizer.rs; redundancy judged by a zlib ratio; unmeasured

## History
- 2026-11-16 b60: created from the Headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
