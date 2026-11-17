---
name: An agent with file search beat a memory store's reported best on LoCoMo
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: evidence+}
---
GPT-4o mini with file search tools and minimal prompt tuning scored 74.0% on LoCoMo, above the 68.5% a specialised memory store reported for its best (graph) variant. One run, no variance, numbers from different setups.

## Sources
- notes/items/letta-com-blog-benchmarking-ai-agent-memory.md: the post's headline; Mem0's number is from Mem0's own paper, adversarial questions dropped, LLM judge, vendor dispute

## History
- 2026-11-16 b61: created from Letta's LoCoMo benchmarking post
