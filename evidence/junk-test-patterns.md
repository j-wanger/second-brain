---
name: Flag tests that cannot catch a regression
aliases: [junk test patterns, vacuous assertions]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Flag self-comparisons, source greps, call-shape assertions, expected values computed by the code under test, mocks that supply the asserted behaviour, and negative controls that pass on the wrong guard.

## Sources
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: the test-audit skill's audit reference

## History
- 2026-11-16 b8: created from the test-audit skill
