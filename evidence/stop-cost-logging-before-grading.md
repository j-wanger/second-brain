---
name: "Stop cost logging before the grader runs"
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Stop logging the agent's model calls before the grader runs, so a model judge's cost is not billed to the agent.

## Sources
- notes/items/hal-cs-princeton-edu.md: hal/agent_runner.py stops Weave logging before grading

## History
- 2026-11-17 b69: created from the HAL site note
