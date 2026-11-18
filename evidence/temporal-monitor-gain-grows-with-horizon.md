---
name: A temporal failure monitor's edge grows with steps left after onset
kind: finding
attached_to:
  - {to: check-properties-over-the-trace, as: evidence+}
---
Over 1,765 injected episodes from 12 corpora, a monitor with memory beat a memoryless one by +0.02 with at most 3 steps after onset, +0.08 at 4 to 8, +0.25 at 9 or more; on some deployments it was negative.

## Sources
- sources/repos/sunnydubey1111__agent-trajectory-sentinel.md: repo README; never computed per seed; the breadth corpora discarded 49 to 55% of episodes

## History
- 2026-11-18 b158: created from the agent-trajectory-sentinel repo study
