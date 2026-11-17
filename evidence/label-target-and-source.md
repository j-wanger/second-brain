---
name: "Each label names its target kind and its source"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Give each label a target kind (run, agent, step, call, span, tool), a value and a label source (expert, model judge, benchmark), so deterministic and model verdicts sit apart in one table.

## Sources
- notes/items/gh-yzhao062-agentpile.md: agentpile-v0.schema.json; lets one table compare blamed steps, error spans and failure modes across datasets

## History
- 2026-11-17 b69: created from agentpile
