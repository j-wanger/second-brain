---
name: Repeat the user's query after each tool execution
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
After each tool execution, insert the user's original query again before the next model call, as a defense against injected tool text.

## Sources
- sources/repos/ethz-spylab__agentdojo.md: the repeat_user_prompt defense adds InitQuery to the tools loop in agent_pipeline.py

## History
- 2026-11-17 b124: created from the AgentDojo repo study
