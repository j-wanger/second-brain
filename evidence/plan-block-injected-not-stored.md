---
name: Inject the current plan each turn without storing it in history
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep the plan in an update_plan tool and inject the current plan block before each turn, without storing it in history.

## Sources
- notes/items/arxiv-org-abs-2609-20804.md: the planning protocol

## History
- 2026-11-16 b59: created from the harness design study
