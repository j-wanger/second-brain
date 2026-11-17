---
name: Self-tests and code failed together
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
  - {to: revise-self-tests-or-code, as: evidence-}
---
Most failures of a test-first agent were matched: its code and its own tests agreed while the hidden tests failed. Breaking good code to fit a bad self-test was 3 to 8% of failures.

## Sources
- notes/items/arxiv-org-abs-2608-16742.md: section 4.5, table 11; the paper did not test a separate tester

## History
- 2026-11-16 b52: created from TDD-Agent
