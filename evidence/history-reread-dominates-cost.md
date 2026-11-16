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

## History
- 2026-11-16 b9: created from the agent token consumption paper
