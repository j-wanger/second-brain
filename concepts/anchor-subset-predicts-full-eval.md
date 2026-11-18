---
name: A small anchor subset may stand in for a costly full eval, with drifting weights
aliases: [tinyBenchmarks, anchor points, eval subset selection]
kind: tradeoff
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: surrogate-scores-cut-eval-labels, type: overlaps, why: "shared: both cut what a full eval costs and fill gaps with predictions; differs: that one corrects a surrogate with random gold labels, this one predicts unseen items from item behaviour on past models"}
merged_into: subset-stratified-by-past-outcome
---
When each item costs a model call, a small anchor subset weighted by past models' item results may predict the full score, though subsets can raise variance. Refit weights as models change; when items are cheap, run all.

## Implementations
- notes/items/arxiv-org-abs-2402-14992.md: tinyBenchmarks keeps about 100 items per scenario chosen from 30 to 395 past models' per-item results and predicts unseen items with item response theory
- bound: notes/items/arxiv-org-abs-2402-14992.md: severe shifts in models break the item parameters, and the subsets need refreshing as models improve (the paper's limitations)
- bound: notes/items/arxiv-org-abs-2402-14992.md: when each item is cheap and deterministic to grade, a subset saves almost nothing; use all items and report observed counts, not predicted scores (inferred)
- bound: notes/items/gh-felipemaiapolo-tinybenchmarks.md: the item model is fitted on hundreds of past models (395); at tens of correlated subjects the fit would likely be noise (the note's inference, unmeasured)

## History
- 2026-11-17 b78: created from tinyBenchmarks; no idea covered predicting a full eval from a small item subset, so new; partial overlap with surrogate-scores-cut-eval-labels (both cut eval cost with predictions, by different means)
- 2026-11-17 b80: refined with the tinyBenchmarks repo; statement unchanged
- 2026-11-17 f-b78: statement hedged (verifier b78, log 11972): item-subsets-raise-variance attached as evidence-, so prediction from a subset is not asserted as settled
- 2026-11-17 f-b80: tinyBenchmarks bound reworded (verifier b80, log 12201): the README remark was about a three-model test set, not training population, and the noise claim is the note's inference; the cheap-items instance line removed (log 12202): the statement and an existing bound already say it; statement unchanged
- 2026-11-17 b125: refined with the tinyBenchmarks repo study; blend-observed-and-predicted-item-scores (technique) attached; statement unchanged
- 2026-11-17 f-b125: verifier b125 (log 17387): tinyBenchmarks repo line removed; the paper line already records 100 anchor items per scenario with IRT prediction; statement unchanged
- 2026-11-18 c: merged into subset-stratified-by-past-outcome: Same rule: "a small anchor subset weighted by past models' item results may predict the full score" vs "estimate a full benchmark's rate from a small subset ... stratify items by their past pass count"; both pick a cheap subset by past item outcomes and warn it can miss; the target is older with more sources.
