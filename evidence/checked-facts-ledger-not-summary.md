---
name: Carry only tool-checked facts across sessions, not a model summary
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Replace model-written compaction summaries with a ledger holding only facts a deterministic tool checked, ranked by strength and keyed by the artifact's hash, so a hallucination cannot carry into the next session; free-text notes are never stored.

## Sources
- notes/items/gh-2akouwu-reverify.md: reverify/ledger.py; the prompt shows a bounded slice and always keeps proof-grade facts

## History
- 2026-11-16 b44: created from the reverify repo; only checked outcomes may write the state that the next session loads
