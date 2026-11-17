---
name: Crashes killed every mutant in a method whose body could be removed unnoticed
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence-}
---
In one method, all 69 ordinary mutants were killed by crashes, yet removing the whole body went unnoticed: a full kill score can hide a suite that checks nothing.

## Sources
- notes/items/arxiv-org-abs-1807-05030.md: Vera-Pérez et al., pseudo-tested methods, jsoup Entities.load; a single case

## History
- 2026-11-16 f-b54: created (verifier b54, log 8158): moved out of implicit-kills-without-asserts, whose statement holds Schuler and Zeller's counts
