---
name: Route a built agent's model calls to one fixed model
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
When grading an agent harness someone built, route every model call it makes through an evaluator-owned gateway to one fixed model, so the score reflects the harness, not the model.

## Sources
- notes/items/arxiv-org-abs-2610-13361.md: AgentSWE benchmark-owned gateway

## History
- 2026-11-16 b52: created from AgentSWE
