---
name: Identical agent runs varied about 2x in cost
aliases: [run-to-run token cost spread]
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: small-gaps-need-intervals, as: evidence+}
---
Over four identical runs per task of one coding agent, the max/min cost ratio averaged about 2x; the "up to 30x" headline is the extreme tail, and expensive tasks varied most.

## Sources
- notes/items/arxiv-org-abs-2604-22750.md: Section 3, Figure 2; one harness on one benchmark, eight models

## History
- 2026-11-16 b9: created from the agent token consumption paper
