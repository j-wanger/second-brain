---
name: A loaded data description made strong models stop looking
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
A data description loaded at start helped early-stopping models by 4.6 points, but investigating models stopped using tools; on those runs accuracy fell from 68% to 31%, and the description itself misled in only 2 of 100 breaks.

## Sources
- notes/items/arxiv-org-abs-2610-20959.md: Sec. 4.2 and App. H; in 25 of 100 sampled breaks the agent skipped its check

## History
- 2026-11-16 b30: created from Same Context, Different Agents
