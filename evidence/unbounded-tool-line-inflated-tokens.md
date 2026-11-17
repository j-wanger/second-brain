---
name: One unbounded tool output line silently inflated run tokens
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: check-the-scoring-instrument, as: evidence+}
---
Unbounded tool output (one grep line of 11.3M characters) silently inflated 67 runs' tokens 100-1000x; a measured 2,000-character per-line cap and paging large diffs from a file in 500-line pages fixed it.

## Sources
- notes/items/arxiv-org-abs-2610-21914.md: found and fixed in the harness (ADR 0015)

## History
- 2026-11-16 b64: created from the pre-registered CodeHealth token-cost study
