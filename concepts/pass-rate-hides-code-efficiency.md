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
Code that passes its tests can still be slow, and a pass rate does not show it. Where performance is part of the intended result, evaluate it as a requirement; otherwise measure it as a diagnostic where useful.

## Implementations
- sources/repos/evalplus__evalplus.md: source of the graded-reference efficiency technique; the framework adds an efficiency evaluation beside its correctness tests
- notes/items/arxiv-org-abs-2607-19653.md: PerfAgent runs the tests, then profiles; among passing patches it keeps the fastest, since agents otherwise stop at the first passing patch (unmeasured)

## History
- 2026-11-17 f-b124: created (verifier b124, log 17289): the resolver's store_gap said passing-code-still-erodes names only structure, so new; overlaps passing-code-still-erodes
- 2026-11-22 b176: second independent source notes/items/arxiv-org-abs-2607-19653.md (second-source pass; both verifiers accepted)
- 2026-11-27 evaluation closeout: statement revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
