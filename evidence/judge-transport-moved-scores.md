---
name: Changing only a judge's transport moved its scores
kind: finding
attached_to:
  - {to: remeasure-checker-on-change, as: evidence+}
---
In one eval harness, model-judge scores moved when only the judge transport changed, so rubric judges need re-baselining after a transport or scale change.

## Sources
- notes/items/gh-fullsend-ai-agent-eval-harness.md: the project's own notes as the study reports them; no numbers given

## History
- 2026-11-16 b45: created from the agent-eval-harness study
- 2026-11-19 b168: attached to remeasure-checker-on-change as evidence+ (promotion pass): changing only the judge transport moved scores
- 2026-11-19 b169: moved from check-the-scoring-instrument to remeasure-checker-on-change (consolidation): judge scores moved on a transport change; already on remeasure-checker-on-change
