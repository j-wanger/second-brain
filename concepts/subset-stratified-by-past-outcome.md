---
name: Stratify a cheap benchmark subset by each item's past outcomes
aliases: [consistency groups, representative eval subset, benchmark subset selection]
kind: process
parent: null
io: {input: "a benchmark with outcomes from prior runs", operation: "group items by past pass count and fill each group's share of the subset", output: "a small subset whose rate estimates the full rate on later runs"}
hubs:
  - {hub: wasted-model-calls, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: judge-eval-by-signal-to-noise, type: borrows_from, why: "both use per-item outcomes from repeat runs; this one to keep the subset's mix of always, sometimes and never-passing items"}
---
To estimate a full benchmark's rate from a small subset across reruns, stratify items by their past pass count, not at random or by repository. Even a good subset can miss by several points, so use it for trends.

## Implementations
- notes/items/arxiv-org-abs-2609-24928.md: 5 to 10% subsets of SWE-bench Verified, groups by exact pass count over prior runs, centroid pick within each group, scored by RMSE across temporal splits
- bound: notes/items/arxiv-org-abs-2609-24928.md: a representative subset keeps typical items and drops odd ones on purpose, so it does not suit a gate that must catch any failure (unmeasured)
- notes/items/gh-felipemaiapolo-tinybenchmarks.md: cluster planted bugs by their catch pattern across variants and spread each cluster across anchor, training, promotion and audit splits instead of a random split (inferred, unmeasured)

## History
- 2026-11-17 b77: created from the trajectory-aware subset selection paper; no idea covered picking a subset that estimates a full benchmark rate
- 2026-11-17 b80: refined with the tinyBenchmarks repo; statement unchanged
