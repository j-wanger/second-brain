---
name: On one EKS cluster, a warm sandbox pool cut grading acquisition time but, at a 2,100 s idle timeout, reserved over twice the on-demand vCPU-hours
kind: finding
attached_to:
  - {to: provision-sandbox-on-demand, as: mixed}
---
In an RL grading A/B, per-run median sandbox acquisition averaged 6.2 s on demand and 0.12 s with a warm pool serving 93–96% of gradings, but with a 2,100 s idle timeout reserved sandbox vCPU-hours rose to 2.46 times on-demand.

## Sources
- sources/web/arxiv-2610-39711.md: Sandman; one cluster, three prewarming pairs, RL grading not interactive agents; trace replays with a 300 s idle timeout estimated warm-hit rates of 94.5–97.7% (an estimate, not run); the pool's steady-state training benefit was inconclusive

## History
- 2026-11-24 b184: created; mixed on provision-sandbox-on-demand: on-demand creation paid seconds per acquisition, the warm pool paid in reserved capacity
- 2026-11-24 f-b184: verifier b184: name now ties the 2.46x reserved vCPU-hours to the 2,100 s idle timeout, as the statement and source do
