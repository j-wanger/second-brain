---
name: One prompt optimizer's gain held for one model family only
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Optimizing one spec-complete prompt per model family gave +0.118 [+0.073, +0.164] for one family and +0.016 [-0.001, +0.035] and +0.006 [-0.007, +0.021] for two others; only the first is distinguishable from zero.

## Sources
- notes/items/arxiv-org-abs-2610-31972.md: Table 1; single company, single agent, no code; token cuts 3.5-7.6%

## History
- 2026-11-16 b19: created from the reproducible offline eval paper
