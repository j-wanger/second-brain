---
name: A distilled experience record gave small gains inside the noise
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence+}
---
On real repository tasks, a frozen distilled experience record gave +1.1 to +4.5 points on four of five held-out solvers and 0 on one; all five confidence intervals crossed zero, while steps dropped on all five.

## Sources
- notes/items/arxiv-org-abs-2609-23570.md: 111 targets x 4 seeds, target-level bootstrap; records were selected by uplift on a separate reference solver; each memory is scoped to one repo and temporal cut, built fresh per target, and never fed gold patches or tests

## History
- 2026-11-16 b18: created from VibeMemBench
