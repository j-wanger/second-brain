---
name: Narrow the tool list to the task before reading any tool output
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Before the agent sees any tool output, one model call reads only the user's task and narrows the tool list to the tools it needs, so injected text cannot reach tools the task never required.

## Sources
- sources/repos/ethz-spylab__agentdojo.md: TOOL_FILTER_PROMPT in agent_pipeline.py; the model outputs a comma-separated list of necessary tool names

## History
- 2026-11-17 b124: created from the AgentDojo repo study
