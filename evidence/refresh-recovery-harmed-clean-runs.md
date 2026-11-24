---
name: For one model on ALFWorld, a harness-applied refresh recovery harmed 6 of 93 clean runs and mixed rescues with harms under stale observations
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
For Qwen3-14B on ALFWorld, an observation-refresh recovery turned 6 of 93 would-be successes into failures under clean observations; at delay 1 in the factual-success cohort with stale observations, its positive average combined 15 rescues with 4 harms, which averages hide.

## Sources
- sources/web/arxiv-2610-00372.md: one model; the recovery is a harness-applied observation refresh, not an agent-run fix loop; small cohorts covering the prefix-feasible tasks, not the full ALFWorld distribution

## History
- 2026-11-24 b189: created from the recovery rescue-and-harm paper, against no-weighted-composite-score
- 2026-11-24 f-b189: verifier b189 (log 23606): statement scopes the 15 rescues and 4 harms to delay 1 in the factual-success cohort, the one setting the source gives them for; evidence+ unchanged
