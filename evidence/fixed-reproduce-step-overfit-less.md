---
name: A required reproduce step overfit less than leaving it to the agent
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Repair agents with reproduce-before-patch as a fixed workflow step overfit far less to their own check than open-process agents that chose when to reproduce.

## Sources
- notes/items/arxiv-org-abs-2506-08311.md: observational; workflow versus open process is confounded by agent design and old models
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: T6, Agentless overfit 3.6-4.9% (from its test logs) against SWE-agent 17.2-26.3% (labelled by an LLM), so the two rates are measured differently

## History
- 2026-11-16 b16: created from the program-repair agent trajectory study
- 2026-11-17 b86: Sources line from the study's supplementary repo
