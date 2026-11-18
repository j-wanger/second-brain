---
name: A review prompt's effect changed sign between models
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Replacing a task-tuned code-review prompt with a neutral one changed F2 by -4.3, -4.5, -0.4 and +6.4 on the four best configurations, so one prompt edit helped one model and hurt others.

## Sources
- sources/repos/ironbee-ai__code-review-benchmarks.md: reports/full-r123/blog_numbers.txt; neutral prompt run once on four configurations picked from the first pass; paired bootstrap over PRs, 4,000 draws

## History
- 2026-11-17 b133: created from the code-review-benchmarks repo study
