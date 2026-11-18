---
name: Agent-written tests can match human tests; judge each test, not its author
aliases: [agent test quality, AI-written test quality]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: agents-add-more-test-doubles, type: overlaps, why: "shared: compares tests agents write with tests people write; differs: that one counts test doubles, this one the tests' power to catch faults"}
  - {to: measure-checker-on-a-panel, type: borrows_from, why: "scoring each test against injected faults is that idea's panel applied test by test"}
---
Tests written by recent coding models can be no weaker than human-written project tests at catching injected faults. Score each test on its own, rather than trusting or discounting a suite by who wrote it.

## Implementations
- sources/repos/doug-leith__claude-python-test-quality.md: every test is scored individually under three independent fault-injection protocols plus a seven-axis design rubric, on tests from real tools rather than synthetic targets (unmeasured)

## History
- 2026-11-17 b122: created from the claude-python-test-quality repo note
