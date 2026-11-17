---
name: Most flaky tests failed at different rates under different test orders
kind: finding
attached_to:
  - {to: vary-noise-sources-across-repeats, as: evidence+}
---
Across 26 Java modules each run 4,000 times, 70 of 98 flaky tests had significantly different failure rates across test orders, so detection should run more orders with fewer runs each.

## Sources
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: chi-square per test across orders; Java Maven modules only

## History
- 2026-11-16 b43: created from Lam et al., flaky-test reruns (ISSRE 2020)
