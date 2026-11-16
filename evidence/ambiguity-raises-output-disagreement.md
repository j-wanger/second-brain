---
name: Ambiguity doubled disagreement between a model's own samples
kind: finding
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: evidence+}
  - {to: find-ambiguity-by-divergent-readings, as: evidence-}
---
Ambiguous rewrites raised GPT-4's intra-model conflict on HumanEval from 14.09% to 28.29% and DeepSeek-V3's from 6.83% to 17.45%. Clear requirements already diverge, so the signal needs a clear-spec baseline.

## Sources
- notes/items/arxiv-org-abs-2604-21505.md: Orchid RQ2; the text says CodeLlama showed no rise while Table 5 shows 23.96% to 38.61%

## History
- 2026-11-16 b26: created from Orchid
