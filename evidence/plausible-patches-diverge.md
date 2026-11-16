---
name: Three in ten passing patches behaved differently from the reference
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Differential tests flagged 29.6% of 877 plausible patches (260) as behaving differently from the reference; running all developer tests missed 82.7% of those, and off-the-shelf generators flagged far fewer (one 5.9%, two none).

## Sources
- notes/items/arxiv-org-abs-2503-15223.md: PatchDiff study RQ2 to RQ4, gpt-4o-mini; stronger models flagged more on 100-patch samples (DeepSeek-V3 39%, Qwen3 47.7%)

## History
- 2026-11-16 b25: created from the PatchDiff study
