---
name: Start-of-run summaries and raw past trajectories did not raise resolution
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
Given at the start of a coding run, summaries and raw past trajectories did not move resolution, even oracle ones (22-24 of 99 against 23 without memory).

## Sources
- notes/items/arxiv-org-abs-2610-27377.md: REM baselines; most conditions run once

## History
- 2026-11-16 b59: created from REM
- 2026-11-16 f-b59: evidence- on raw-value-summary-key removed (verifier b59, log 9094): summaries and raw trajectories failed alike, so the result favours no form over raw; attached to memory-timing-schedule only
