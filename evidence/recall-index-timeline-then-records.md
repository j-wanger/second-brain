---
name: Recall in three steps, compact index, neighbours, then full records by ID
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Serve memory recall as three tools: a compact search index (about 50-100 tokens a hit), a timeline of a hit's neighbours, and full records fetched by ID (500-1,000 tokens each) only on request.

## Sources
- notes/items/gh-thedotmack-claude-mem.md: claude-mem's search, timeline and get_observations tools over FTS5 plus optional vectors

## History
- 2026-11-16 b61: created from claude-mem
