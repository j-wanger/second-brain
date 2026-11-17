---
name: Discard a violating call and retry, adding the reason after repeated failures
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Discard a rule-breaking tool call and prompt again; after a set number of failures, write the violation reason into context so it can retry compliantly. With open-weight models, backtrack to the tool name and resample instead.

## Sources
- notes/items/arxiv-org-abs-2512-23738.md: Agent-C Algorithms 2 and 3 (emit_error for closed models)

## History
- 2026-11-17 b74: created from Agent-C
