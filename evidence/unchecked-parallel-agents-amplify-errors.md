---
name: Parallel agents combined without a check amplified errors
kind: finding
attached_to:
  - {to: single-writer-agents, as: evidence+}
---
Error amplification was 17.2x for independent agents whose outputs were concatenated and 4.4x for a centralized design where one agent synthesizes; centralized cut context-omission errors by 66.8% and contradictions by 36.4%, independent changed neither.

## Sources
- notes/items/arxiv-org-abs-2512-08296.md: Section 4.4; error categories come from LLM or BERTScore judges, and in code the orchestrator has no explicit verify step, so the effect comes from one model reading everything at the end (note's inference)
- sources/repos/ybkim95__agent-scaling.md: scripts/error_amplification_analysis.py defines the factors as coordination overhead tokens (re-planning, failed-tool retries, inter-agent error messages) per successful task against one agent, hardcoded from the paper, estimated once

## History
- 2026-11-16 b13: created from Towards a Science of Scaling Agent Systems
- 2026-11-18 b164: Sources line from the agent-scaling repo study (the factor's definition)
