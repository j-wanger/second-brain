---
name: Add a parallel arm whose outputs are only concatenated
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To separate what coordination adds from what parallel exploration adds, run N agents in parallel and have the aggregator only concatenate their outputs, with no voting or cross-checking.

## Sources
- sources/repos/ybkim95__agent-scaling.md: agent_scaling/agents/multiagent_independent.py, the synthesis_only aggregator (unmeasured)

## History
- 2026-11-18 b164: created from the agent-scaling repo study
