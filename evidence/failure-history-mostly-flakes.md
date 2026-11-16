---
name: Tests that both passed and failed were often flaky
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
At one large company, 46,694 of 115,160 test targets that both passed and failed were flaky, so rerunning tests that failed recently mostly reruns flakes; a rerun on the same commit separates flakes from breaks.

## Sources
- notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md: Google's TAP paper (Table II), read with Hammant's post

## History
- 2026-11-16 b24: created from Test Impact Analysis
