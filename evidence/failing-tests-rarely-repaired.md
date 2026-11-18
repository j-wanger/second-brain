---
name: Most failing tests were never repaired later in the chain
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
---
Along chains of 20 requests, only 14-33% of the tests that failed were ever repaired, and the per-request failure rate did not fall as a chain progressed (3-6%).

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: 55,545 graded requests, first attempts of ten models on 280 chains; observational

## History
- 2026-11-17 b113: created from the BOBA-bench repository
