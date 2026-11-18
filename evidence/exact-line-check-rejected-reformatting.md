---
name: An exact-line test-preservation check rejected a correct fix with reformatted assertions
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A correct fix whose only test change was harmless spacing inside assertions scored zero: the exact-line preservation check rejected it 30/30. A hard-coded-output heuristic in the same grader had a reported miss.

## Sources
- notes/items/gh-pooriaarab-benchmark-test-weakening.md: repair-reformat policy; the check relies on a one-line assertion grammar that does not fit real test files; heuristic miss in issue #26, no rate
- sources/repos/pooriaarab__benchmark-test-weakening.md: paper macros: a semantics-preserving test reformat earns 0.0 [0.0, 11.4] percent full success, a lexical preservation limit

## History
- 2026-11-16 b67: created from benchmark-test-weakening
- 2026-11-18 b149: Sources line from the benchmark-test-weakening repo study
