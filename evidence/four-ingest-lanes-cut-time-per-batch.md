---
name: Four parallel ingest lanes cut active time per batch from 27.9 to 11.9 minutes
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Ingest of disjoint-source batches in four parallel lanes took 11.9 active minutes per batch over 143 batches, against 27.9 over 16 serial batches; each batch took about as long (21.8 vs 24.5 minutes). Uncontrolled comparison.

## Sources
- sources/runs/run-lanes-throughput.md: own run; from commit times, not preregistered; verifier count, batch size and source type changed over the period

## History
- 2026-11-18 b166: created from own run run-lanes-throughput
