---
name: Rules checked before each action stopped unsafe embodied tasks at a small cost to safe ones
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Rules checked before each agent action cut embodied unsafe-task success to 0% while safe-task success fell from 58.62% to 54.26%; model-drafted rules reached 87.26% on risky code; each check cost about 1-3 ms.

## Sources
- notes/items/arxiv-org-abs-2503-18666.md: Sec. 5.2-5.5; no benign code set measures over-blocking and no baseline against a model judge

## History
- 2026-11-16 b41: created from the AgentSpec paper
