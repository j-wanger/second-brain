---
name: Classify an agent's test assertions and prints by AST to see if they are oracles
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Sort assertions in agent-written tests with rule-based AST classifiers into sanity, property, relational and exact checks, and value-revealing prints into content, structural summary and exception or status, to see whether the tests check or only observe.

## Sources
- notes/items/arxiv-org-abs-2602-07900.md: RQ2

## History
- 2026-11-16 b50: created from the agent-written tests study
