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
- sources/repos/LongjuBai__agent_token_consumption_analysis.md: the paper's analysis repo; README summary only, no numbers: usage varies across repeated runs

## History
- 2026-11-16 b9: created from the agent token consumption paper
- 2026-11-17 b98: Sources line from the paper's analysis repo
- 2026-11-17 f-b98: the human-difficulty rider removed from the analysis repo's Sources line (verifier b98, missed item, log 14218); it is now an Implementations line on human-time-is-a-chosen-difficulty-scale
