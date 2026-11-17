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
- notes/items/arxiv-org-abs-2609-04167.md: validation matrix: original passes functional, bug fails it, a non-compliant fix passes functional but fails the constraint test, the gold fix passes both
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: docker_validation.py runs empty, non-compliant and gold patches; an instance is rejected unless each lands in its required cell

## History
- 2026-11-16 b7: created from TestPrism
- 2026-11-16 b42: source added from the review-constraint test paper
- 2026-11-17 b91: Sources line added, from the SWE-Gate repository
