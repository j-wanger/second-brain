---
name: One review pass beat an unbounded review loop on code tasks
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Capping a reviewer-driven fix loop at one pass beat running it to convergence on code tasks, where unbounded cost 2.6x and spent the step budget on unlandable fixes; on a domain without an oracle, unbounded was slightly better.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/continual_learning/METHODOLOGY.md; single seed, one arm lost to a host reboot

## History
- 2026-11-18 b151: created from the Ouroboros repo study
