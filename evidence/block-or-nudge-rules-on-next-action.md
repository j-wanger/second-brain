---
name: Check each proposed action against rules that block or nudge
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Check each proposed action before it runs: block submitting before patching or validating, and repeated loops; only append a message for a long stay in one phase or repeated file views. Each rule carries a fixed message.

## Sources
- notes/items/arxiv-org-abs-2608-06701.md: LivePlan rules.py and default_rules.json; oscillation is a cycle repeated twice in a 30-step window
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: LivePlan repo default_rules.json: skipped phases and oscillation block, a 7-step dwell and repeated views only append a message

## History
- 2026-11-16 b51: created from LivePlan
- 2026-11-17 b96: Sources line from the LivePlan repo
