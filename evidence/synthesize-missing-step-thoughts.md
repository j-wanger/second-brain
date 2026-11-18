---
name: Fill missing thoughts on tool-call steps with a model
kind: technique
attached_to:
  - {to: mix-agent-training-data, as: technique}
---
For training trajectories whose tool-call steps carry no reasoning, have a small model (o4-mini) write one concise reasoning sentence from the agent's perspective, given the history truncated to 500 characters per step.

## Sources
- sources/repos/neulab__agent-data-protocol.md: scripts/generate_thoughts_std.py

## History
- 2026-11-18 b144: created from the Agent Data Protocol repo
