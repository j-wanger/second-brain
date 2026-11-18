---
name: "Agent-written tests can match human tests; score each test, not the suite"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Tests written by recent coding models can be no weaker than human-written project tests at catching injected faults. Score each test individually under fault injection, not at suite level.

## Sources
- sources/repos/doug-leith__claude-python-test-quality.md: every test is scored individually under three independent fault-injection protocols plus a seven-axis design rubric, on tests from real tools rather than synthetic targets (unmeasured)

## History
- 2026-11-18 c: demoted from idea agent-tests-judged-per-test-not-by-author: "Score each test individually under fault injection" is measure-checker-on-a-panel ("score it on ... wrong candidates it must reject") applied test by test, as its own borrows_from says; the first sentence ("no weaker than human-written tests") is a measured result.
