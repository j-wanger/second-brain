---
name: Asking a model to classify and clarify ambiguity often hurt
kind: finding
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: evidence+}
---
Model classify-then-clarify baselines (Vanilla Repair, ClarifyGPT-auto) often made Pass@1 worse or added 400-500% more text to the description.

## Sources
- notes/items/arxiv-org-abs-2505-07270.md: SpecFix baselines, Sec. V

## History
- 2026-11-16 b26: created from SpecFix
