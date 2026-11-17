---
name: Past-outcome strata beat random subsets
kind: finding
attached_to:
  - {to: subset-stratified-by-past-outcome, as: evidence+}
---
Grouping items by past pass count alone beat random subsets by 31 to 51% RMSE against the full resolve rate; at 10% on model changes RMSE went from 0.0730 to 0.0498.

## Sources
- notes/items/arxiv-org-abs-2609-24928.md: Tables 3, 5, 7 over 45 reruns, 6 model changes and 7 framework changes; p-values optimistic because samples overlap (Jaccard 0.35); code-repair benchmarks only

## History
- 2026-11-17 b77: created from the subset selection paper
