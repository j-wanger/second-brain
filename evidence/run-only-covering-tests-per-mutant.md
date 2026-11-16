---
name: "Run only the tests that cover each mutant"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Dry-run the suite once to record per-test coverage and timing. Mark a mutant no test covers as NoCoverage without running it, and run only the covering tests for the rest.

## Sources
- notes/items/gh-stryker-mutator-stryker-js.md: StrykerJS mutant-test-planner.ts; static mutants need a full reload

## History
- 2026-11-16 b28: created, from StrykerJS
