---
name: In one benchmark's Docker team runs, concurrency 10 hit the container-startup timeout; a c=3 version did not
kind: finding
attached_to:
  - {to: cap-parallel-agents-at-the-constraint, as: evidence+}
---
In CooperBench Docker team runs (10-pair core subset, one run each), concurrency 10 had member agents hit the 120 s startup timeout from 20 parallel container creations; a later c=3 version, which changed other things too, avoided it.

## Sources
- sources/repos/cooperbench__CooperBench.md: docs/BENCHMARK_RESULTS.md runs 5, 7 and 9; not a clean concurrency ablation, since the c=3 run is a later version

## History
- 2026-11-24 b182: created from the CooperBench repo study, item 32
