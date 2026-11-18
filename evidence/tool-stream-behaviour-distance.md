---
name: Compare agent runs by their tool-call stream
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Compare agent runs by their normalized tool-call stream at three levels, unigram Jensen-Shannon, bigram Jensen-Shannon and compression distance, and test the between-arm to within-arm ratio against label permutation.

## Sources
- sources/repos/proteus-evolve__Proteus.md: proteus/measure/stream.py; levels pre-committed; unmeasured

## History
- 2026-11-18 b150: created from the Proteus repo study
