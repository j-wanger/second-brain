---
name: Keep human-written intent apart from a rebuildable index
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Store what can be rebuilt from transcripts (messages, a full-text index, derived summaries) in a disposable database, and keep what a person wrote (hints, tags, links) in a separate durable store, so deleting and rebuilding the index loses nothing human-written.

## Sources
- sources/repos/asheshgoplani__agent-deck.md: recall schema.go and docs/recall.md; unmeasured

## History
- 2026-11-17 b115: created from the agent-deck repo study
