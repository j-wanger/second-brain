---
name: Tests that both passed and failed were often flaky
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
At one large company, 46,694 of 115,160 test targets that both passed and failed were flaky, so rerunning tests that failed recently reruns many flakes.

## Sources
- notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md: Google's TAP paper (Table II), read with Hammant's post

## History
- 2026-11-16 b24: created from Test Impact Analysis
- 2026-11-16 f-b24: verifier b24 (logs 3049-3050): 'mostly' dropped, since 46,694 of 115,160 is not most; the same-commit rerun technique moved out of the statement to a Sources line on rerun-failures-on-same-code
