---
name: Agent-written tests can match human tests; score each test, not the suite
aliases: [agent test quality, AI-written test quality]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: agents-add-more-test-doubles, type: overlaps, why: "shared: compares tests agents write with tests people write; differs: that one counts test doubles, this one the tests' power to catch faults"}
  - {to: measure-checker-on-a-panel, type: borrows_from, why: "scoring each test against injected faults is that idea's panel applied test by test"}
status: dropped
demoted_to: agent-tests-judged-per-test-not-by-author
---
Tests written by recent coding models can be no weaker than human-written project tests at catching injected faults. Score each test individually under fault injection, not at suite level.

## Implementations
- sources/repos/doug-leith__claude-python-test-quality.md: every test is scored individually under three independent fault-injection protocols plus a seven-axis design rubric, on tests from real tools rather than synthetic targets (unmeasured)

## History
- 2026-11-17 b122: created from the claude-python-test-quality repo note
- 2026-11-17 f-b122: verifier b122 (log 16953): second sentence and name restricted to what the source gives (score each test individually, not at suite level); 'rather than trusting or discounting a suite by who wrote it' was the resolver's inference
- 2026-11-18 c: demoted to technique agent-tests-judged-per-test-not-by-author on measure-checker-on-a-panel: "Score each test individually under fault injection" is measure-checker-on-a-panel ("score it on ... wrong candidates it must reject") applied test by test, as its own borrows_from says; the first sentence ("no weaker than human-written tests") is a measured result.
