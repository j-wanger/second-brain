---
name: Three ways a judge can search a failed log for the decisive step
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
To find the decisive error in a failed multi-agent log, a model judge reads the whole log at once, walks it step by step with a yes or no verdict until the first yes, or binary-searches its halves.

## Sources
- sources/repos/ag2ai__Agents_Failure_Attribution.md: Automated_FA/Lib/utils.py all_at_once, step_by_step and binary search; the step judge is told not to be overly critical since it stops at its first flag; an ambiguous half choice is picked at random

## History
- 2026-11-17 b110: created from the Who&When repo study; whole-trace-read-beat-stepwise holds the measured comparison
