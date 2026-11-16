---
name: Label a resource flake by a corrected rate test against baseline
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Call a test resource-affected when its failure rate under a throttled setting differs from baseline by a chi-squared test (p < 0.05, Benjamini-Hochberg corrected) and it still passes at least once there.

## Sources
- notes/items/arxiv-org-abs-2310-12132.md: Section III; a study budget of 300 runs per configuration, which the note warns is too costly to copy

## History
- 2026-11-16 b16: created from the computational-resources flaky-test study
