---
name: Choose how many items to keep from their redundancy
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep all items when there are 8 or fewer; keep one per group when simhash finds 3 or fewer groups; otherwise cut at the knee of the unique-bigram curve, raising the count 20% when the kept subset is too redundant.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: adaptive_sizer.rs; redundancy judged by a zlib ratio; unmeasured

## History
- 2026-11-16 b60: created from the Headroom repo study
