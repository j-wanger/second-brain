---
name: Make condenser training data by replaying the condenser trigger
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
Replay each training trajectory through the agent's own summarizing-condenser trigger logic. A trajectory with n condensations yields n + 1 trajectory records, matching the condensed history the agent would see, plus n condenser records holding prompt and generated summary.

## Sources
- sources/repos/neulab__agent-data-protocol.md: agents/openhands_sdk/condensation_sft.py and its README

## History
- 2026-11-18 b144: created from the Agent Data Protocol repo
