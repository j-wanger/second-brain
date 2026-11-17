---
name: Weighted parent sampling and a model bandit beat simpler search
kind: finding
attached_to:
  - {to: search-from-an-archive, as: evidence+}
  - {to: pick-proposer-model-by-gain, as: evidence+}
---
In one evolutionary code search, weighted parent sampling beat hill-climbing, which plateaued early, and beat random search; a bandit choosing the proposer model beat one model and a uniform ensemble.

## Sources
- notes/items/arxiv-org-abs-2509-19349.md: ShinkaEvolve section 5, Figure 9; circle packing only, single-task curves reported qualitatively, so weak evidence

## History
- 2026-11-16 b16: created from ShinkaEvolve
- 2026-11-17 b105: also attached to the new idea pick-proposer-model-by-gain, which covers choosing among proposer models
