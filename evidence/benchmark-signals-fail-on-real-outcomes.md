---
name: Benchmark-trained critic signals failed on real user outcomes
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Critics trained only on benchmark data scored AUC 0.45 to 0.48 on real outcomes, and their Best@8 pick was 12.3 points below random. Process features that cost 15 to 21 benchmark points barely predicted real outcomes.

## Sources
- notes/items/arxiv-org-abs-2603-03800.md: section 4.2 and Table 7 (insufficient testing −0.01, loop behavior +0.06 on real data); outcomes are PR merge and code survival in production traces

## History
- 2026-11-16 b13: created from the rubric-supervised critic paper
