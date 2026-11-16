---
name: Write down how each ambiguous outcome counts in the score
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Define the score explicitly instead of inheriting a tool's: the mutation-testing default counts Timeout as detected (detected = Killed + Timeout over Killed, Timeout, Survived, NoCoverage) and drops compile and runtime errors. Decide the timeout rule yourself and record it.

## Sources
- notes/items/gh-stryker-mutator-mutation-testing-elements.md: the metrics library's score; for planted bugs a timeout may be a caught infinite loop or a harness fault

## History
- 2026-11-16 b10: created from the mutation-testing-elements schema
