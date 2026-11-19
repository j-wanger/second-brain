---
name: One unbounded tool output line silently inflated run tokens
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: evidence+}
---
Unbounded tool output (one grep line of 11.3M characters) silently inflated 67 runs' tokens 100-1000x; a measured 2,000-character per-line cap and paging large diffs from a file in 500-line pages fixed it.

## Sources
- notes/items/arxiv-org-abs-2610-21914.md: found and fixed in the harness (ADR 0015)

## History
- 2026-11-16 b64: created from the pre-registered CodeHealth token-cost study
- 2026-11-19 b169: moved from keep-loaded-context-small and check-the-scoring-instrument to reduce-bulky-input-before-the-model-reads-it (consolidation): per-call tool output capped before the model read it, not what is loaded every turn; the two catch-all proposals conflicted (tool-interface-is-context vs keep-loaded-context-small), and the cap reduces raw output rather than redesigning one tool
