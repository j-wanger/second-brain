---
name: Write down how each ambiguous outcome counts in the score
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Define the score explicitly instead of inheriting a tool's: the mutation-testing default counts Timeout as detected (detected = Killed + Timeout over Killed, Timeout, Survived, NoCoverage) and drops compile and runtime errors. Decide the timeout rule yourself and record it.

## Sources
- notes/items/gh-stryker-mutator-mutation-testing-elements.md: the metrics library's score; for planted bugs a timeout may be a caught infinite loop or a harness fault
- notes/items/arxiv-org-abs-2410-00752.md: TestGenEval's per-mutant timeout is max(10 s, 1.5 times the test time) under a 3600 s cap, which hits about 20% of files and adds about 1.1% average uncertainty; its code leaves open whether a timeout counts as killed

## History
- 2026-11-16 b10: created from the mutation-testing-elements schema
- 2026-11-16 b25: Sources line from TestGenEval
- 2026-11-16 f-b25: TestGenEval Sources line gained the cap's reported effect, moved from mutation-cap-adds-uncertainty (verifier b25, log 3185); statement unchanged
