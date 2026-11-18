---
name: Check each test breaks when its target is dropped
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
A test-writing rule: make sure each test breaks if the behaviour it tests is dropped.

## Sources
- notes/items/gh-dubzzz-fast-check.md: a rule in the maintainer's test-writing skill for agents (unmeasured)
- sources/repos/dubzzz__fast-check.md: the same rule in the shipped javascript-testing-expert skill: drop the condition Y and see the test fail before keeping it (unmeasured)

## History
- 2026-11-16 b57: created from fast-check
- 2026-11-17 b122: Sources line from the fast-check repo note
