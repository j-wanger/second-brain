---
name: Configured ranking weights changed only the printed score
aliases: [FTS5 rank ignores bm25 weights]
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A full-text index sorted by its default rank used unweighted scoring, so column weights changed only the printed score, not the order: in a toy table a title hit ranked second under the default rank, first under the weighted expression.

## Sources
- notes/items/gh-tobi-qmd.md: SQLite FTS5 ORDER BY rank versus an explicit weighted bm25 expression; toy table only, effect on a live index unmeasured

## History
- 2026-11-16 b8: created from qmd
- 2026-11-16 f-b8: reattached from check-the-scoring-instrument to the new idea check-ranking-by-order (verifier b8: a search ranker is not grading code, and the store had no idea about retrieval configuration)
