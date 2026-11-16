---
name: Pack the start brief by excerpt tiers within a byte budget
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Pack the session-start brief into a byte budget: every page first gets a 256-byte excerpt, leftover bytes deepen pages to 500-byte excerpts and then whole bodies, and pages that do not fit are listed by path.

## Sources
- notes/items/gh-akitaonrails-ai-memory.md: ai-memory tiered session brief, default 4,000 bytes; fixed parts such as the untrusted-data fence are never traded for content (unmeasured)

## History
- 2026-11-16 b31: created from ai-memory
