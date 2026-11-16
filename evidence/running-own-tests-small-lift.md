---
name: Telling an agent to run its tests gave a small lift
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
On reproducing reported bugs as tests, an agent scored 15.9%, and 18.5% when told to run its tests; zero-shot methods scored 3.6% to 9.4%.

## Sources
- notes/items/arxiv-org-abs-2406-12952.md: SWT-Bench Table 2; one model, 2024; the lift is small and untested for significance
- notes/items/gh-logic-star-ai-swt-bench.md: repo README table restates agents over zero-shot

## History
- 2026-11-16 b25: created from SWT-Bench
- 2026-11-16 b28: Sources line added, from the SWT-Bench repo
