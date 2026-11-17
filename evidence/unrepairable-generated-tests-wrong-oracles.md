---
name: Most generated tests that could not be repaired had wrong oracles
status: dropped
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
A repair step fixed about half of failing generated tests (52% and 47%); of 50 it could not repair, 74% had wrong oracles, so the expected value, not the setup, was the residual problem.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen section II-E, two Java benchmarks

## History
- 2026-11-16 b50: created from MutGen
- 2026-11-16 f-b50: dropped (verifier b50, log 7408): not evidence for checker-sees-intent-not-code; no idea covers generated tests' oracles (store_gap)
