---
name: "A stratified subset can estimate a full benchmark's rate"
aliases: [consistency groups, representative eval subset, benchmark subset selection, tinyBenchmarks, anchor points, eval subset selection, "A small anchor subset may stand in for a costly full eval, with drifting weights"]
kind: process
parent: null
theme: evaluation
io: {input: "a benchmark with outcomes from prior runs", operation: "group items by past pass count and fill each group's share of the subset", output: "a small subset whose rate estimates the full rate on later runs"}
hubs:
  - {hub: wasted-model-calls, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: judge-eval-by-signal-to-noise, type: borrows_from, why: "both use per-item outcomes from repeat runs; this one to keep the subset's mix of always, sometimes and never-passing items"}
---
To estimate a full benchmark's rate from a subset across reruns, stratifying items by past pass count is one option. Check its accuracy for the intended use; it can support rate decisions, never claims that every required case passed.

## Implementations

- bound: notes/items/arxiv-org-abs-2402-14992.md: severe shifts in models break the item parameters, and the subsets need refreshing as models improve (the paper's limitations)
- sources/repos/malusamayo__CRBugBench.md: CRBugBench draws subsets by seeded round-robin across repositories, so large repositories do not dominate (unmeasured; the stratifier this idea advises against)
- sources/repos/SAILResearch__swe-agent-subset-selection.md: the replication package groups instances by past pass/fail outcome and picks within each group from sanitized trajectory embeddings, for cheap agent regression testing
- notes/items/arxiv-org-abs-2402-14992.md: tinyBenchmarks keeps about 100 items per scenario chosen from 30 to 395 past models' per-item results and predicts unseen items with item response theory
- notes/items/arxiv-org-abs-2609-24928.md: 5 to 10% subsets of SWE-bench Verified, groups by exact pass count over prior runs, centroid pick within each group, scored by RMSE across temporal splits
- bound: notes/items/arxiv-org-abs-2609-24928.md: a representative subset keeps typical items and drops odd ones on purpose, so it does not suit a gate that must catch any failure (unmeasured)
- bound: notes/items/arxiv-org-abs-2402-14992.md: when each item is cheap and deterministic to grade, a subset saves almost nothing; use all items and report observed counts, not predicted scores (inferred)
- bound: notes/items/gh-felipemaiapolo-tinybenchmarks.md: the item model is fitted on hundreds of past models (395); at tens of correlated subjects the fit would likely be noise (the note's inference, unmeasured)
- sources/repos/cooperbench__CooperBench.md: the core subset is stratified by repository pair counts with a floor of one per language, seed 42, expected to track the full rate without eval data (the contrasted practice, unmeasured)
## History
- 2026-11-17 b77: created from the trajectory-aware subset selection paper; no idea covered picking a subset that estimates a full benchmark rate
- 2026-11-17 b80: refined with the tinyBenchmarks repo; statement unchanged
- 2026-11-17 f-b80: tinyBenchmarks split-balancing line moved to the consumption layer (verifier b80, log 12204): it is a project's plan for its own splits; statement unchanged
- 2026-11-17 b103: refined with the subset-selection replication package; statement unchanged
- 2026-11-17 b120: refined with the CooperBench repo study; statement unchanged
- 2026-11-18 c: merged in anchor-subset-predicts-full-eval (Same rule: "a small anchor subset weighted by past models' item results may predict the full score" vs "estimate a full benchmark's rate from a small subset ... stratify items by their past pass count"; both pick a cheap subset by past item outcomes and warn it can miss; the target is older with more sources.)
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/6 (sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md; review/evaluation-6-idea-rewordings-2026-11-27.md) (shortened by one word to fit the body cap; accepted by the reviewer); Atlas recording at the evaluation theme closeout.
