---
name: A quality list re-sent at every checkpoint ended with less erosion
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
  - {to: passing-code-still-erodes, as: evidence+}
---
Mean erosion at checkpoint 8: control 0.298, quality prompt at start only 0.249, gotcha list every checkpoint 0.083, full prompt every checkpoint 0.074. With 3 runs per arm, a sign test cannot separate the arms.

## Sources
- notes/items/gh-godagoo-slopcheck-deslop.md: one model, one TypeScript app, eight cumulative specs; the note checked the JSONL logs against the README; the cheap list carried most of the effect
- sources/repos/godagoo__slopcheck-deslop.md: the repo study: experiment README table (cp8 0.2984, 0.2485, 0.0828, 0.0735); n=3 per cell, large variance, one model; every arm passed 24/24 own tests

## History
- 2026-11-16 b60: created from slopcheck-deslop; exposure at each checkpoint, not at start, moved the level
- 2026-11-17 b128: Sources line from the slopcheck repo study
