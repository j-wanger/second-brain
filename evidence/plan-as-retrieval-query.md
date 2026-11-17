---
name: "Query memory with the agent's plan, not the task text"
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
aliases: [plan-based retrieval]
---
Have the agent write a short plan first and retrieve memory with that plan as the query, so lessons match the intended approach rather than the task's surface wording.

## Sources
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning embeds the agent's plan and appends the top 3 insights once at start
- sources/repos/KangsanKim07__MemoryTransferLearning.md: retrieval embeds a 3-4 sentence model-written plan, matches it to insight-title embeddings, appends the top 3 to the system prompt and asks the agent to say which memory it uses

## History
- 2026-11-15 b2: created from Memory Transfer Learning
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to memory-index-retrieve-read (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-17 b97: Sources line from the Memory Transfer Learning code repo
