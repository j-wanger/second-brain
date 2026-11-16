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
- notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md: a CI guard against vacuous API contract tests landed after a test-suite incident

## History
- 2026-11-16 b8: created from the test-audit skill
- 2026-11-16 b11: Sources line from The Test Suite Was the Incident
