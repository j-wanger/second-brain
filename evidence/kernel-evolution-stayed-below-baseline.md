---
name: An evolution run on GPU kernels never beat its baseline
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
A 25-iteration run evolving attention kernels improved from 11.5% to 3.2% slower than baseline, never beating it, with 8 of 25 programs failing compilation; the authors blame an abstract combined score and missing profiling data.

## Sources
- sources/repos/algorithmicsuperintelligence__openevolve.md: single run; the top-level README still lists 2-3x speedups for this example (the case to avoid)

## History
- 2026-11-17 b111: created from the OpenEvolve repo study
