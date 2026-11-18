---
name: Count net gain, with regressions, not apparent gain
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Score each item resolved or not both with and without the change and count flips in both directions. Items the change broke offset the ones it fixed.

## Sources
- notes/items/arxiv-org-abs-2511-16858.md: refinement's apparent gain of 8 was a net gain of +5, since 2 resolved instances became unresolved
- notes/items/gh-skillberry-ai-cap-evolve.md: the gate records by name which tasks a candidate broke and which it fixed
- notes/items/arxiv-org-abs-2607-10113.md: SkillGen (cited) selects a skill by repaired failures minus new regressions
- notes/items/gh-quqxui-rsi-flow.md: a round reran only the original failures, so 57 original successes went unscored and no regression conclusion was possible (the case to avoid)
- sources/repos/quqxui__RSI-Flow.md: stage 6 accepts only if improvements reach min_improvement and new regressions stay within max_new_regressions; a missing outcome is inconclusive

## History
- 2026-11-16 b13: created from the SWE-bench test-overfitting study
- 2026-11-16 b23: Sources line from cap-evolve; statement unchanged
- 2026-11-16 b30: Sources line from the skill-library lifecycle survey; statement unchanged
- 2026-11-16 f-b23: Sources line from RSI-Flow as the case to avoid, moved from rescore-earlier-tasks-after-evolving (verifier b23, log 2861); statement unchanged
- 2026-11-18 b150: Sources line from the RSI-Flow repo study; statement unchanged
