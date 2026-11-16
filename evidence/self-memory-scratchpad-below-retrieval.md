---
name: A rewritten self-memory scratchpad trailed plain retrieval, within noise
status: dropped
kind: finding
attached_to:
  - {to: append-only-memory, as: evidence+}
---
On LongMemEval-S with GPT-4o-mini, one 4,096-token scratchpad the model rewrites after each session scored 42% (n=100, 95% CI 32 to 52) against 47.2% for basic retrieval (n=500). The interval covers 47.

## Sources
- notes/items/dikrana-dev-blog-agent-memory-revisited.md: MemDelta, checked by the note; unmatched arms and a chat-recall benchmark

## History
- 2026-11-16 b35: created from Agent Memory, Revisited
- 2026-11-16 f-b35: dropped (verifier b35, log 4726): the same MemDelta result already sits in verbatim-rag-matches-memory-systems, now with a Sources line from this note; as evidence+ for append-only-memory it rested on a gap within noise
