---
name: Build the session preamble from docs in sorted order, with no ranking
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Build the session-start preamble deterministically: read the rules file, the doc catalog and every code-map doc in sorted order, with no ranking or embeddings, so the same disk state gives the same preamble; on a render error, abort visibly.

## Sources
- notes/items/liao-gg-blog-agents-dont-need-memory.md: operator's preamble loader and pi adapter

## History
- 2026-11-16 b61: created from Liao's agent-memory post
