---
name: Most flaky tests failed in groups that share a cause
aliases: [systemic flakiness]
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
Clustering 810 flaky tests by co-failing runs found 45 groups in 10 of 22 projects; 606 of 810 (75%) sat in a group, mean 13.5 tests per group. Causes: networking 25, outside dependency 14, filesystem pollution 5, timeout 4.

## Sources
- notes/items/arxiv-org-abs-2504-16777.md: Systemic Flakiness, Java only, one dataset, causes judged by outsiders; pooled over tests: 12 of 22 projects had no group and three projects supply 402 of the 606

## History
- 2026-11-16 b32: created from Systemic Flakiness
