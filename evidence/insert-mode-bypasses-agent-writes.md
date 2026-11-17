---
name: Run a memory agent with its own write decisions bypassed
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Run a memory agent in an insert mode that writes each chunk straight into its archival store, bypassing the agent's own decisions about what to save, beside a chat mode that sends chunks as messages for it to handle.

## Sources
- sources/repos/HUST-AI-HYZ__MemoryAgentBench.md: Letta handler in agent.py; the two modes' results are not compared in the repo

## History
- 2026-11-17 b94: created from the MemoryAgentBench repo note
