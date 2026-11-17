---
name: Show a prompt section only after the agent declares an event
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Add a prompt section, such as the patch format, only after an agent-declared event, such as stating a hypothesis, so it appears when it applies.

## Sources
- notes/items/arxiv-org-abs-2403-17134.md: construct_base_prompt adds the fix format only in the collect and fix states; unmeasured on its own

## History
- 2026-11-16 b58: created from RepairAgent (ICSE 2025)
