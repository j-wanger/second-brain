---
name: Inputs chosen by set cover scored lower on held-out mutants
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Greedy set cover over a kill matrix reached 98.0% of witnessed mutants with two inputs per problem; selected on one half of the mutants (split by id hash) and scored on the other, it reached 94.8%.

## Sources
- notes/items/arxiv-org-abs-2609-22220.md: section 6, analyze_cover.py and analyze_holdout.py

## History
- 2026-11-16 b56: created from the KernelBench checker study
