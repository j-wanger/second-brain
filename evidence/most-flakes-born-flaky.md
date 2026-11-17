---
name: Most flaky tests were flaky from the commit that added them
kind: finding
attached_to:
  - {to: check-new-tests-for-flakiness, as: evidence+}
---
75% of flaky tests were flaky from the commit that added them.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 flaky-test survey, Sec. 5.1.9
- notes/items/docs-datadoghq-com-tests-flaky-tests-early-flake-detection.md: Lam et al. 2020 via Datadog's docs: 184 of 245 flaky tests in 55 Java projects (75%), 85% counting edited tests; non-deterministic 29 of 33, order-dependent victims 60%; detectors stronger than plain reruns

## History
- 2026-11-16 b35: created from the flaky-test survey
- 2026-11-16 b63: Sources line from Datadog's Early Flake Detection docs (Lam et al. 2020); statement unchanged
