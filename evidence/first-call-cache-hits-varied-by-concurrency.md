---
name: First-call prompt-cache hits differed between a serial and a parallel run
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence-}
---
The same prompt and model got 70.9% of first-call input from cache when tasks ran serially, against 40.6% when they ran in parallel on one account, and no vendor offers a knob to force a miss.

## Sources
- sources/repos/hyang0129__onlycodes.md: codex_call1_cache_seed_diff.md and 03_method.md; 91 and 93 tasks, one arm; the seeds differ in more than concurrency

## History
- 2026-11-17 b131: created from the onlycodes repo study
- 2026-11-18 f-b131: renamed; the old name asserted scheduling as the cause, which the source calls a theory since the two seeds differ in more than concurrency (verifier b131, log 18180)
- 2026-11-19 b169: moved from check-the-scoring-instrument to cost-beside-accuracy (consolidation): same prompt's cost shifted with scheduling, bounding cost comparisons
