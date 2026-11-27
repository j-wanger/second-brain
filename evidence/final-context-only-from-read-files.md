---
name: "One benchmark limits the final answer to files the agent read"
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
In one source benchmark's contract, the agent's final action waits until it has read at least 3 files, and an unread final file moves to a suggested-unread list. Reads show access, not that needed text was delivered.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: openai_context_agent.py, min_reads 3 and max_actions 9

## History
- 2026-11-17 b124: created from the Agent Retrieval Bench repo study
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-idea-rewordings-2026-11-26.md); Atlas recording at the evaluation theme closeout.
