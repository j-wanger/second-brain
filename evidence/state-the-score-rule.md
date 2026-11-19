---
name: Write down how each ambiguous outcome counts in the score
kind: technique
attached_to:
  - {to: state-the-score-definition, as: technique}
---
Define the score explicitly instead of inheriting a tool's: the mutation-testing default counts Timeout as detected (detected = Killed + Timeout over Killed, Timeout, Survived, NoCoverage) and drops compile and runtime errors. Decide the timeout rule yourself and record it.

## Sources
- notes/items/gh-stryker-mutator-mutation-testing-elements.md: the metrics library's score; for planted bugs a timeout may be a caught infinite loop or a harness fault
- notes/items/gh-stryker-mutator-stryker-js.md: StrykerJS caps each mutant at timeoutFactor x net time + timeoutMS (1.5, 5000 ms) and counts a timeout as detected
- notes/items/gh-trailofbits-necessist.md: Necessist skips a file whose unmodified run fails, records passed, failed, timed-out or nonbuildable per removal, and reports only passed
- notes/items/arxiv-org-abs-2410-00752.md: TestGenEval's per-mutant timeout is max(10 s, 1.5 times the test time) under a 3600 s cap, which hits about 20% of files and adds about 1.1% average uncertainty; its code leaves open whether a timeout counts as killed
- +1 more like these: notes/items/gh-sourcefrog-cargo-mutants.md (one outcome per mutant by priority: unviable, then timeout, then caught, then missed; a timeout is its own outcome, not a catch)
- +1 more like these: notes/items/gh-pooriaarab-benchmark-test-weakening.md (killed only on a real assertion failure, never timeout or evaluator error)

## History
- 2026-11-16 b10: created from the mutation-testing-elements schema
- 2026-11-16 b25: Sources line from TestGenEval
- 2026-11-16 b28: Sources line added, from StrykerJS
- 2026-11-16 b29: Sources line from Necessist; statement unchanged
- 2026-11-16 f-b25: TestGenEval Sources line gained the cap's reported effect, moved from mutation-cap-adds-uncertainty (verifier b25, log 3185); statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b67: Sources line from benchmark-test-weakening; statement unchanged
- 2026-11-17 f-b71: verifier b71 (log 11026): Sources line from cargo-mutants, moved from ordered-mutant-outcome-classes; statement unchanged
- 2026-11-19 b169: moved from check-the-scoring-instrument to state-the-score-definition (consolidation): member of the new idea state-the-score-definition
