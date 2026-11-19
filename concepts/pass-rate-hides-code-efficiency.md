---
name: A pass rate hides how efficient passing code is
aliases: [code efficiency score]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: passing-code-still-erodes, type: overlaps, why: "shared: a pass rate hides a quality of code that passes; differs: that one is structure growing verbose across iterations, this one is how fast the passing code runs"}
---
Code that passes its tests can still be slow, and a pass rate does not show it. Score the efficiency of passing code separately from correctness.

## Implementations
- sources/repos/evalplus__evalplus.md: source of the graded-reference efficiency technique; the framework adds an efficiency evaluation beside its correctness tests

## History
- 2026-11-17 f-b124: created (verifier b124, log 17289): the resolver's store_gap said passing-code-still-erodes names only structure, so new; overlaps passing-code-still-erodes
