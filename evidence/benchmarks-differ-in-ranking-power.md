---
name: Benchmarks differed widely in ratio and in ranking agreement
status: dropped
dropped_why: "verifier b112 (log 15898): the example table never relates the ratio to decision accuracy (gsm_symbolic_p2 has a higher ratio than arc_easy yet 40% against 93%), so it is not evidence+ for judging an eval by signal-to-noise"
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
In one released example output, decision accuracy at 150M parameters ranged from 40% (gsm_symbolic_p2) to 93% (arc_easy) across benchmarks, and signal-to-noise at 13B from 37.8 (openbookqa) to 242.1 (hellaswag).

## Sources
- sources/repos/allenai__signal-and-noise.md: README example output of snr_simple.py, not a headline result; decision accuracy targets a 1B model; the ratio-to-accuracy correlation is not readable in this clone

## History
- 2026-11-17 b112: created from the signal-and-noise repo study
- 2026-11-17 f-b112: dropped (verifier b112, log 15898): shows only that benchmarks differ, not that the ratio predicts ranking power; no idea it supports
