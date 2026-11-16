---
name: A plain survival filter beat a learned critic at picking training data
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Selecting fine-tuning data, critic selection solved 239 of 500 against 233 base, while the plain survival=1 filter solved 252: the deterministic label beat the learned critic.

## Sources
- notes/items/arxiv-org-abs-2603-03800.md: Table 4

## History
- 2026-11-16 b13: created from the rubric-supervised critic paper
