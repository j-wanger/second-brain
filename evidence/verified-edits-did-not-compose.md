---
name: Individually verified gains inverted when merged
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
Ten per-task gains, each verified on its own, scored -0.062 when merged into one change: verified edits did not compose.

## Sources
- notes/items/gh-skillberry-ai-cap-evolve.md: cap-evolve's MEASUREMENT_FINDINGS.md: tau2 airline, gpt-oss-120b at temperature 0; one benchmark, one model; the note proposes adding changes one at a time with a fresh measurement after each
- sources/repos/skillberry-ai__cap-evolve.md: docs/MEASUREMENT_FINDINGS.md: ten branches merged per function measured -0.0617; in a later merge one mechanism (+0.220 alone) inverted while another survived

## History
- 2026-11-16 b23: created from cap-evolve
- 2026-11-18 b156: Sources line from the cap-evolve repo study
