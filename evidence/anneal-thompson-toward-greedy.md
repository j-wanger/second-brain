---
name: Sharpen Thompson sampling toward greedy as the budget runs out
kind: technique
attached_to:
  - {to: weight-parents-by-descendants, as: technique}
---
Multiply both Beta parameters of the parent sampler as the evaluation budget runs out, so parent sampling turns greedy near the end (off by default).

## Sources
- notes/items/gh-metauto-ai-hgm.md: HGM TS_sample cool_down

## History
- 2026-11-16 b62: created, from the HGM repo
