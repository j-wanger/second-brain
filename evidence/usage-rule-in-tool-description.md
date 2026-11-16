---
name: Put a tool's usage rule in its own description
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Write each usage rule into the description of the tool it governs, where the action happens, such as "do not poll repeatedly" on a status tool and "do not cancel because a child is slow" on a cancel tool.

## Sources
- notes/items/gh-open-inspect-background-agents.md: get-child-status and cancel-child tool text; unmeasured

## History
- 2026-11-16 b37: created from Open-Inspect background agents
