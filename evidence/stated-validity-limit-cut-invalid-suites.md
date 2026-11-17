---
name: Stating the validity limit cut invalid generated suites
kind: finding
attached_to:
  - {to: brief-generators-by-fault-family, as: evidence+}
---
Stating in the generator's brief the limit past which inputs fail the correct implementation cut invalid generated suites to 6%; without a stated limit a generator could not tell when it crossed the line.

## Sources
- notes/items/arxiv-org-abs-2609-22220.md: the note's account of the paper's ladder; the comparison rate without the limit is not given

## History
- 2026-11-16 b56: created from the KernelBench checker study
- 2026-11-16 f-b56: moved to brief-generators-by-fault-family (verifier b56, log 8565): it is about what a generator's brief contains, not scoring a checker on a panel
