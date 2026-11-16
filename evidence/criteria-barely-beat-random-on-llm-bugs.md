---
name: Coverage and mutation score barely predict catching LLM bugs
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence-}
---
Suites grown by statement coverage, branch coverage or mutation score differed little in detecting hard LLM bugs (effect sizes near 0.5) and, at a fixed test budget, barely beat random selection.

## Sources
- notes/items/arxiv-org-abs-2609-09315.md: Table V and Finding 3; 100 repeats per fault and criterion, faults of difficulty at least 0.75, small Python benchmarks

## History
- 2026-11-16 b27: created from the traditional test criteria study
