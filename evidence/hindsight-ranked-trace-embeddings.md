---
name: Train retrieval embeddings on hindsight rankings from agent traces
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
---
Take sessions where the agent searched and opened files before finding what it needed, have an LLM rank in hindsight what would have helped at each step, and train the embedding so its similarities match those rankings.

## Sources
- notes/items/cursor-com-blog-semsearch.md: Cursor's custom embedding model; labels come from agent behaviour, not generic code similarity

## History
- 2026-11-17 b81: created from Cursor's semantic search posts
