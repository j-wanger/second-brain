---
name: Measure a checker on right and wrong candidates, not one reference
aliases: [test suite validity, over-specified tests, valid-alternative panel]
kind: principle
parent: independent-verifier
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: obligations-before-prohibitions, type: overlaps, why: "shared: a one-sided check has a trivial pass; differs: here the checker itself is scored on both sides"}
---
Applied to a test suite or other checker: passing one reference and failing the unfixed state overrates it. Score it on hidden valid alternatives it must accept and wrong candidates it must reject, or over-specified and under-checking tests pass.

## Implementations
- notes/items/arxiv-org-abs-2610-12289.md: TestPrism scores each generated suite against a hidden per-task panel of the initial state, the reference, four valid alternatives and five invalid candidates from real agents

## History
- 2026-11-16 b7: created from TestPrism as a child of independent-verifier (adds the false-reject side of measuring a checker); joint-success-on-panel, reference-only-test-score-overstates and test-suite-failure-mix attached
