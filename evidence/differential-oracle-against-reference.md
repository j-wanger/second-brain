---
name: Flag a passing patch whose extra-test results differ from the reference
aliases: [intramorphic oracle]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run extra tests on the reference fix and on each patch that already passed, compare the test-name-to-status maps, and flag any difference. The reference is the oracle, so no model judge is needed.

## Sources
- notes/items/arxiv-org-abs-2506-09289.md: UTBoost; flags still need human confirmation that the original tests were inadequate

## History
- 2026-11-16 b16: created from UTBoost
