---
name: Size the compaction nudge from recent tool outputs
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
Nudge the agent to compact when headroom drops under the larger of 10% of the limit and 2x the largest of the last 3 outputs, capped at half the limit, so one large output cannot skip the nudge.

## Sources
- sources/repos/facebookresearch__context-language-models.md: clm_harness/utils/budget.py; with small outputs this equals the 90% rule (unmeasured)

## History
- 2026-11-17 b125: created from the Context Language Models repo study
