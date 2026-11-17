---
name: An early-turn router did worse than prompt-only routers on new repositories
kind: finding
attached_to:
  - {to: route-on-early-turn-evidence, as: evidence-}
---
On the repository-disjoint SWE-smith test split, the gpt-5-mini early-turn router scored 0.48 to 0.55 against 0.63 for prompt-only baselines; the authors blame distribution shift between repositories.

## Sources
- notes/items/arxiv-org-abs-2607-00053.md: SWE-Router, results discussion

## History
- 2026-11-17 b75: created from SWE-Router
