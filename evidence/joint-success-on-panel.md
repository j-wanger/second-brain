---
name: Count a test suite good only if it passes the whole panel
aliases: [JSF, joint success]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Per task, a suite scores 1 only if it fails on the initial state, accepts every valid alternative and rejects every invalid candidate. Report valid-accepted and invalid-rejected rates beside it.

## Sources
- notes/items/arxiv-org-abs-2610-12289.md: TestPrism Sec 2.6; with a reference-only panel the joint score equals the usual fail-then-pass rate, so that rate is an upper bound

## History
- 2026-11-16 b7: created from TestPrism
