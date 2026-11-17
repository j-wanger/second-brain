---
name: Keep only tasks the baseline sometimes solves
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Before comparing conditions, run each task several times without the intervention and keep only those solved 1 or 2 of 3 times; in one study 47% were always solved and 27% never.

## Sources
- notes/items/arxiv-org-abs-2604-11088.md: Sec. 5 screening of all 500 tasks
- notes/items/gh-leaplabthu-absolute-zero-reasoner.md: AZR's optional non_extremes filter keeps tasks with solve rate strictly between 0 and 1; the note proposes flagging planted bugs caught by every variant or none
- notes/items/arxiv-org-abs-2608-18280.md: the note proposes a one-time anchor pass marking items every variant passes or every variant fails, so later runs spend budget on informative items (unmeasured)

## History
- 2026-11-16 b58: created from "Guardrails Beat Guidance" (arXiv 2604.11088)
- 2026-11-17 b70: Sources line added, from Absolute Zero Reasoner
- 2026-11-17 b79: Sources line from the issue-resolution difficulty paper
