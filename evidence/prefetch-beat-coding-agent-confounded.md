---
name: A one-shot grep pre-fetch beat a coding agent's own search, confounded by format
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: evidence-}
---
On sampled completion sets with the same backbone, a one-shot grep pre-fetch beat a general coding agent searching on its own (edit similarity about 80 against 55); the gap may be output format under a one-line prompt.

## Sources
- notes/items/arxiv-org-abs-2601-23254.md: GrepRAG section 6, Table 8, against Claude Code v2.1.98; the format reading is the note's inference

## History
- 2026-11-17 b80: created from GrepRAG
