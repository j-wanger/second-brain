---
name: Compare agent architectures with prompts, tools and caps held fixed
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To compare agent architectures, hold prompts, tools and the iteration cap fixed, change only the topology, and log each architecture's overhead in messages and tokens relative to a single agent.

## Sources
- notes/items/arxiv-org-abs-2512-08296.md: five topologies on six benchmarks; prompts were not tuned per architecture, so results are a floor for such designs

## History
- 2026-11-16 b13: created from Towards a Science of Scaling Agent Systems
