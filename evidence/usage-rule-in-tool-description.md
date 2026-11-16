---
name: Put a tool's usage rule in its own description
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Write each usage rule into the description of the tool it governs, such as "do not poll repeatedly" on a status tool and "do not cancel because a child is slow" on a cancel tool.

## Sources
- notes/items/gh-open-inspect-background-agents.md: get-child-status and cancel-child tool text; unmeasured

## History
- 2026-11-16 b37: created from Open-Inspect background agents
- 2026-11-16 f-b37: moved from enforce-advice-at-action-points to small-always-loaded-layer, beside place-fact-on-lowest-timely-level (verifier b37, log 5133): a rule in tool text is advice held in context with no check; 'where the action happens' dropped from the statement for the same reason
