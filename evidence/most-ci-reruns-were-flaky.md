---
name: Most CI reruns were flaky and reruns cost hours of waiting
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Of 52,610 real reruns in GitHub Actions, 67.7% were flaky; rerun builds waited 19 hours on average against 0.3 hours. With reruns up to 10 times, 99% of flaky jobs passed within five.

## Sources
- notes/items/arxiv-org-abs-2602-02307.md: Flaky Builds in GitHub Actions; Java projects only; the paper has internal count errors

## History
- 2026-11-16 b32: created from Flaky Builds in GitHub Actions
