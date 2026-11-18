---
name: Benchmarks differed widely in ratio and in ranking agreement
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
In one released example output, decision accuracy at 150M parameters ranged from 40% (gsm_symbolic_p2) to 93% (arc_easy) across benchmarks, and signal-to-noise at 13B from 37.8 (openbookqa) to 242.1 (hellaswag).

## Sources
- sources/repos/allenai__signal-and-noise.md: README example output of snr_simple.py, not a headline result; decision accuracy targets a 1B model; the ratio-to-accuracy correlation is not readable in this clone

## History
- 2026-11-17 b112: created from the signal-and-noise repo study
