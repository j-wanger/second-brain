---
name: Memory across a task stream helped, but went stale at a schema drift
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: evidence+}
  - {to: retrieve-by-current-step, as: evidence+}
---
On a 40-question task stream, memory carried across tasks beat stateless by +0.22 to +0.37, about 33% cheaper per question, but after a schema drift stale lessons scored 0.0 on q20-q24, and lessons were stored after failures, not retrieved before.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/continual_learning/METHODOLOGY.md; one run, 1 seed; cost claim unverified; low effort is an unisolated confound

## History
- 2026-11-18 b151: created from the Ouroboros repo study
