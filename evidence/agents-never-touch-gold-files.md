---
name: Coding agents never opened any needed file on about a third of samples
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
In logged coding-agent runs, the agent never touched any gold file on 27-35% of file-retrieval samples.

## Sources
- notes/items/arxiv-org-abs-2607-24882.md: logged agent runs over 427 samples from 25 repos
- sources/repos/eyuansu62__agent-retrieval-bench.md: repo paper text; 35.2% for one strict-context agent and 27.2-29.3% for Codex over 287 samples; against fused retrieval at top 20, 0.164 of samples were retriever-only and 0.077 agent-only

## History
- 2026-11-16 b30: created from Agent Retrieval Bench
- 2026-11-17 b124: Sources line from the Agent Retrieval Bench repo study
