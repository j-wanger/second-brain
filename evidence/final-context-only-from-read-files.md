---
name: The final answer may cite only files the agent read
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Refuse the agent's final action until it has read at least 3 files, and reject any final file it never read, moving it to a separate suggested-unread list, so the answer context is a subset of what was read.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: openai_context_agent.py, min_reads 3 and max_actions 9

## History
- 2026-11-17 b124: created from the Agent Retrieval Bench repo study
