---
name: Red-team the grader with a canary and wrong, empty and hedging answers
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Before a run, score each graded question against a canary that must pass and a planted wrong, an empty and a hedging answer that must fail. Any violation blocks the run; unmeasured questions make it inconclusive, not passed.

## Sources
- sources/repos/intel__dokimi.md: eval/redteam.py

## History
- 2026-11-17 b132: created from the dokimi repository
