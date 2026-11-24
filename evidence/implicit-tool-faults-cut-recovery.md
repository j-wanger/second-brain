---
name: In ToolMaze, implicit semantic tool faults cut recovery rates 37.15% against explicit errors, and fault tolerance lagged task completion
kind: finding
attached_to:
  - {to: plant-a-fault-to-run-the-recovery-path, as: evidence+}
---
In ToolMaze, with faults injected at pre-specified tool nodes, implicit semantic failures, whose corrupted output looks valid, cut recovery rates by 37.15% against explicit errors, and fault tolerance did not scale at the rate of task completion.

## Sources
- sources/web/arxiv-2606-05806.md: procedurally generated DAG tasks, not open-ended environments; faults sit in tool outputs, not in code a product's own check verifies

## History
- 2026-11-24 b189: created from the ToolMaze paper, against plant-a-fault-to-run-the-recovery-path
