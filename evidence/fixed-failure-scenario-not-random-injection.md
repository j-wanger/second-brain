---
name: Give each failure episode a fixed, deterministic scenario rather than random fault injection
kind: technique
attached_to:
  - {to: plant-a-fault-to-run-the-recovery-path, as: technique}
---
Assign each failure episode a fixed, deterministic failure scenario that takes precedence over stochastic injection, since random failures can conflate recovery-policy quality with environment luck: a transient failure that vanishes on the next call may make indiscriminate retrying look robust.

## Sources
- sources/web/arxiv-2608-11977.md: Bench2Robust; failures are simulated rather than taken from real incidents; tool-use benchmark slices, not a product's own verification check

## History
- 2026-11-24 b189: created from the Bench2Robust paper, against plant-a-fault-to-run-the-recovery-path
- 2026-11-24 f-b189: verifier b189 (log 23603): statement restores the source's hedges ('can conflate', 'may make ... look robust') in place of flat claims
