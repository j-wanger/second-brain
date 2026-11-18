---
name: Weight parents by score times a bonus that decays with use
aliases: [novelty bonus, parent sampling weight]
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Sample each parent with weight sigmoid(10 x (score - 0.5)) x 1/(1 + children), so good variants are favored and the bonus fades as a variant is reused. Exclude variants that already score perfectly.

## Sources
- notes/items/arxiv-org-abs-2505-22954.md: Darwin Godel Machine choose_selfimproves, score_child_prop; k=2 parents per generation on SWE-bench, k=4 on Polyglot
- notes/items/arxiv-org-abs-2509-19349.md: ShinkaEvolve weights a sigmoid of fitness relative to the archive median by 1/(1 + number of offspring)
- notes/items/gh-jennyzzt-dgm.md: choose_selfimproves, method score_child_prop, in the repo
- notes/items/gh-sakanaai-shinkaevolve.md: the repo's WeightedSamplingStrategy normalises by median and MAD, default lambda 10
- sources/repos/jennyzzt__dgm.md: second repo study: the same sigmoid(10*(score-0.5)) times 1/(1+children) weights in the parent selector

## History
- 2026-11-16 b6: created from Darwin Godel Machine
- 2026-11-16 b16: Sources line from ShinkaEvolve; statement unchanged
- 2026-11-16 b21: Sources line from the DGM repo; statement unchanged
- 2026-11-16 b23: Sources line from the ShinkaEvolve repo; statement unchanged
- 2026-11-17 b133: Sources line from the DGM repo study; statement unchanged
