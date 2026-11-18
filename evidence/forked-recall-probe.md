---
name: Probe recall in a forked call that never re-enters the run
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
After each turn, a forked call asks for the constraints verbatim and its answer never re-enters the conversation; high recall with a violation marks knew-but-broke, not forgot.

## Sources
- notes/items/arxiv-org-abs-2604-28031.md: DriftBench restatement_probe.j2; knows-but-violates is adherence below 4 with probe accuracy of at least 0.8

## History
- 2026-11-16 b12: created from DriftBench
- 2026-11-18 b136: Sources line added from the DriftBench repo study
- 2026-11-18 f-b136: kruthof__driftbench line removed (verifier b136, log 18697): the b12 note line already cites DriftBench's restatement probe
