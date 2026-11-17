---
name: Count an assertion non-trivial only if it depends on the code under test
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Score generated tests deterministically: count an assertion as non-trivial only if its value depends on the code under test, so tests that pass by asserting nothing show up.

## Sources
- notes/items/gh-githubnext-testpilot.md: CodeQL queries AssertionQuality.qll and TrivialTest.ql

## History
- 2026-11-16 b57: created from the TestPilot repo study
