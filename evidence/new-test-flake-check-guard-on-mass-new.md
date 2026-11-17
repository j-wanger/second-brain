---
name: Switch off new-test repeats when too much looks new, and say so
kind: technique
attached_to:
  - {to: check-new-tests-for-flakiness, as: technique}
---
When more than 30 suites, and more than 30% of suites, appear new, as after a broken known-tests list or a mass rename, turn new-test repeats off for the session and report it; the count condition keeps small projects covered.

## Sources
- notes/items/docs-datadoghq-com-tests-flaky-tests-early-flake-detection.md: getIsFaultyEarlyFlakeDetection in dd-trace-js, read in code

## History
- 2026-11-16 b63: created from Datadog's Early Flake Detection docs
