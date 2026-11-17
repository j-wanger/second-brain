---
name: Personalized mobile tasks failed mostly for want of clarification
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
The best mobile agent scored 60.4% overall, falling from 94.4% on easy explicit tasks to 44.2% on hard personalized ones; 66.7% of its personalized failures were insufficient clarification.

## Sources
- notes/items/arxiv-org-abs-2604-08455.md: KnowU-Bench Table 2 and Figure 3, Claude Sonnet 4.6; personalized scores use a model judge validated on only 26 trajectories
- sources/repos/ZJU-REAL__KnowU-Bench.md: leaderboard.json, 60.4 overall, 81.0 general, 44.2 personalized over 192 tasks, one run; site lists Clarify errors at 66.7% and Partial at 27.1%

## History
- 2026-11-16 b66: created from KnowU-Bench
- 2026-11-17 b109: Sources line from the KnowU-Bench repo study
