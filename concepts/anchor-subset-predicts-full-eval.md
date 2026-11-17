---
name: A small anchor subset can stand in for a costly full eval, with drifting weights
aliases: [tinyBenchmarks, anchor points, eval subset selection]
kind: tradeoff
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: surrogate-scores-cut-eval-labels, type: overlaps, why: "shared: both cut what a full eval costs and fill gaps with predictions; differs: that one corrects a surrogate with random gold labels, this one predicts unseen items from item behaviour on past models"}
---
When each item costs a model call, a small anchor subset weighted by item behaviour on past models can predict the full score. Its weights drift as models change, so refit them; when items are cheap, run them all.

## Implementations
- notes/items/arxiv-org-abs-2402-14992.md: tinyBenchmarks keeps about 100 items per scenario chosen from 30 to 395 past models' per-item results and predicts unseen items with item response theory
- bound: notes/items/arxiv-org-abs-2402-14992.md: severe shifts in models break the item parameters, and the subsets need refreshing as models improve (the paper's limitations)
- bound: notes/items/arxiv-org-abs-2402-14992.md: when each item is cheap and deterministic to grade, a subset saves almost nothing; use all items and report observed counts, not predicted scores (inferred)
- bound: notes/items/gh-felipemaiapolo-tinybenchmarks.md: the item model needs hundreds of past subjects; the README calls the error on three test models not meaningful, so tens of correlated variants give a fit that is noise
- notes/items/gh-felipemaiapolo-tinybenchmarks.md: where the agent run is the expense and grading every item is deterministic and cheap, scoring fewer items saves almost nothing and adds variance (unmeasured)

## History
- 2026-11-17 b78: created from tinyBenchmarks; no idea covered predicting a full eval from a small item subset, so new; partial overlap with surrogate-scores-cut-eval-labels (both cut eval cost with predictions, by different means)
- 2026-11-17 b80: refined with the tinyBenchmarks repo; statement unchanged
