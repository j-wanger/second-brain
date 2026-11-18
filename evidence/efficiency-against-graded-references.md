---
name: Score code efficiency against references of graded speed
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Score a passing sample's efficiency by matching its CPU instruction count against reference solutions of graded speed, rather than average speedup, and only on tasks where at least 10 of 100 samples pass.

## Sources
- sources/repos/evalplus__evalplus.md: docs/evalperf.md and evalperf.py, Differential Performance Score; the docs say average speedup is biased toward tasks with larger efficiency gaps

## History
- 2026-11-17 b124: created from the EvalPlus repo study
