---
name: Re-reading the carried history was the largest cost
aliases: [cache reads dominate]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
With the full history re-sent each round, cache reads were the largest cost in every phase of a coding run, even at their discount; per-round spikes came from actions that add content, such as file views and test output.

## Sources
- notes/items/arxiv-org-abs-2604-22750.md: Section 5, one model only
- notes/items/arxiv-org-abs-2606-30560.md: TraceLab: median step about 119K cached prefix tokens, 875 appended; context grew on 99.6% of steps; cache reads 59.5% of cost
- sources/repos/LongjuBai__agent_token_consumption_analysis.md: the paper's analysis repo; README summary only: input tokens dominate cost even with caching, early phases context-heavy and later ones generation-heavy

## History
- 2026-11-16 b9: created from the agent token consumption paper
- 2026-11-16 b42: source added from TraceLab
- 2026-11-17 b98: Sources line from the paper's analysis repo
