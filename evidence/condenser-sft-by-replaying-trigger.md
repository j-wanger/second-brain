---
name: Make condenser training data by replaying the condenser trigger
kind: technique
attached_to:
  - {to: mix-agent-training-data, as: technique}
---
Replay each training trajectory through the agent's own summarizing-condenser trigger logic. A trajectory with n condensations yields n + 1 trajectory records, matching the condensed history the agent would see, plus n condenser records holding prompt and generated summary.

## Sources
- sources/repos/neulab__agent-data-protocol.md: agents/openhands_sdk/condensation_sft.py and its README

## History
- 2026-11-18 b144: created from the Agent Data Protocol repo
- 2026-11-18 f-b144: reattached from learn-the-context-policy to mix-agent-training-data (verifier b144, log 19422): replaying the agent's fixed condenser trigger builds training data that matches what the agent sees; it does not replace a fixed trigger with a learned policy
