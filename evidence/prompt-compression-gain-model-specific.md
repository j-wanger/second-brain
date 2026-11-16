---
name: A prompt optimizer's gain was clear for one model family of three
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Optimizing one spec-complete prompt per model family gave +0.118 [+0.073, +0.164] for one family and +0.016 [-0.001, +0.035] and +0.006 [-0.007, +0.021] for two others; only the first is distinguishable from zero.

## Sources
- notes/items/arxiv-org-abs-2610-31972.md: Table 1; single company, single agent, no code; token cuts 3.5-7.6%

## History
- 2026-11-16 b19: created from the reproducible offline eval paper
- 2026-11-16 f-b19: moved from select-changes-with-the-deployed-agent to small-gaps-need-intervals, name reworded (verifier b19, log 2202: each family ran its own optimization, so no change's value was compared across models; the intervals are what show two of three gains indistinguishable from zero)
