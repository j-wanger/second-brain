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

## History
- 2026-11-16 b6: created from Darwin Godel Machine
