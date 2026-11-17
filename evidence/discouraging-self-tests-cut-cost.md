---
name: Telling agents not to write their own tests cut calls and tokens
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Discouraging self-written tests cut API calls by 35% and 25% and input tokens by 49% and 33% for two models, with no significant outcome change; encouraging tests added 20% output tokens for another.

## Sources
- notes/items/arxiv-org-abs-2602-07900.md: RQ3, Wilcoxon and bootstrap on cost

## History
- 2026-11-16 b50: created from the agent-written tests study
