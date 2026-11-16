---
name: Hiding more code cut test pass rate far more than test adequacy
aliases: [target-hidden vs all-hidden]
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Going from hiding only the target code to hiding all code bodies cost 2.5-9.1 points of generated-test pass rate but only 0.1-3.7 points of kill-completeness, so pass rate is a poor proxy for how well a test checks.

## Sources
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench Sec. 5.3, across configurations

## History
- 2026-11-16 b9: created from Req2Test-Bench
