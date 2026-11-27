---
name: "Generate labelled teaching explanations for tool-call steps that lack reasoning"
kind: technique
attached_to:
  - {to: mix-agent-training-data, as: technique}
---
For training steps that carry no reasoning, one pipeline had a small model (o4-mini) write a concise reasoning sentence from the history, truncated to 500 characters per step; label it generated teaching material, not the agent's reasoning.

## Sources
- sources/repos/neulab__agent-data-protocol.md: scripts/generate_thoughts_std.py

## History
- 2026-11-18 b144: created from the Agent Data Protocol repo
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
