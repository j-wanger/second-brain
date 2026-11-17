---
name: Carry only tool-checked facts across sessions, not a model summary
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Replace model-written compaction summaries with a ledger holding only facts a deterministic tool checked, ranked by strength and keyed by the artifact's hash, so a hallucination cannot carry into the next session; free-text notes are never stored.

## Sources
- notes/items/gh-2akouwu-reverify.md: reverify/ledger.py; the prompt shows a bounded slice and always keeps proof-grade facts
- sources/repos/2akouwu__reverify.md: reverify/ledger.py; written every round; model prose and guesses are discarded as never trusted

## History
- 2026-11-16 b44: created from the reverify repo; only checked outcomes may write the state that the next session loads
- 2026-11-17 b86: Sources line from a second reverify note
