---
name: "The test executor is a script, not a model"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Make the component that runs code against tests a plain script: it runs code plus tests and returns pass or the error text to the coding agent.

## Sources
- notes/items/arxiv-org-abs-2312-13010.md: section 3, test executor

## History
- 2026-11-16 b55: created, from the AgentCoder paper note
