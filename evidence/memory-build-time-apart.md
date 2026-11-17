---
name: Record memory build time apart from query time
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
For each memory agent, record memory-construction time separately from query time.

## Sources
- notes/items/gh-hust-ai-hyz-memoryagentbench.md: agent.py handlers
- sources/repos/HUST-AI-HYZ__MemoryAgentBench.md: every memory-agent call returns input and output tokens, memory-construction time and query time

## History
- 2026-11-17 b81: created from the MemoryAgentBench repo
- 2026-11-17 b94: Sources line from the MemoryAgentBench repo note
