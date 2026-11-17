---
name: Test re-runs came from unknown runners and cut output
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Redundant test re-runs traced to not knowing the repository's test runner, truncated or filtered output, and loops without change; a harness prompt with nothing against re-runs matched a weaker harness's re-run rate.

## Sources
- notes/items/arxiv-org-abs-2609-30725.md: section 3.3 and A.2.1

## History
- 2026-11-16 b52: created from the cost-inefficient behaviours paper
