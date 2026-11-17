---
name: Single runs of one coding agent spread by several points
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Across 10 runs on 500 tasks, single-run resolution rates spanned 2.2 to 6.0 points between best and worst run, standard deviation 0.7 to 1.8 points: as large as gains papers claim from one run.

## Sources
- notes/items/arxiv-org-abs-2602-07150.md: Table 1, three open models, two scaffolds, 60,000 trajectories
- notes/items/arxiv-org-abs-2608-13867.md: cites the same study: 2.2 to 6.0 pp single-run spread over 60,000 trajectories, standard deviation above 1.5 pp even at temperature 0 (secondary)
- sources/repos/ASSERT-KTH__vestige.md: the study's analysis tool hard-codes the observed standard deviations 0.7%, 1.5% (median) and 1.8% from its SNR analysis

## History
- 2026-11-16 b17: created from On Randomness in Agentic Evals
- 2026-11-16 b18: Sources line from Engineering Reliable Coding Agents; statement unchanged
- 2026-11-17 b86: Sources line from the study's vestige repo
