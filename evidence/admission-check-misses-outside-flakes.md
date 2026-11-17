---
name: A new-test flake check misses flakes caused outside the test
kind: finding
attached_to:
  - {to: check-new-tests-for-flakiness, as: evidence-}
---
Checking tests as they are added misses flakes caused by later changes outside the test, 15% in Lam et al., and flakes that come only from the environment.

## Sources
- notes/items/docs-datadoghq-com-tests-flaky-tests-early-flake-detection.md: Lam et al. OOPSLA 2020 as read by the note; the environment-only class is not counted

## History
- 2026-11-16 b63: created from Datadog's Early Flake Detection docs
