---
name: Throttled resources expose flakes a normal run hides
aliases: [resource-affected flaky tests]
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Across 52 projects, 46.5% (283 of 608) of flaky tests changed failure rate under throttled CPU, memory, disk or network. The baseline showed only 86 flaky failures, and most affected tests rose less than 25 times over baseline.

## Sources
- notes/items/arxiv-org-abs-2310-12132.md: Silva et al., 300 runs per configuration, mostly Java on Linux at extreme throttles; CPU drove Java and JavaScript, memory drove Python (mostly one project); 0.5 CPU with 2 GiB was the most cost-effective size; fixes reported back were README notes and looser assertions

## History
- 2026-11-16 b16: created from the computational-resources flaky-test study
