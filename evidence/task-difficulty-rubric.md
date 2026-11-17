---
name: Describe each task on a fixed rubric of difficulty features
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Score each task on a fixed rubric of difficulty features with small integer scales, such as solution_hint, fix_localization, verification_difficulty, test_edge_case_coverage and debugging_complexity, as inputs for predicting difficulty.

## Sources
- notes/items/arxiv-org-abs-2604-00594.md: 28 rubric features, 15 used by default, scored by a model judge; the note would tag planted bugs by hand with a few of them

## History
- 2026-11-17 b76: created from the agentic-benchmark IRT paper
