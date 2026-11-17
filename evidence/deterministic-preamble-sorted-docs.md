---
name: Build the session preamble from docs in sorted order, with no ranking
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Build the session-start preamble deterministically: read the rules file, the doc catalog and every code-map doc in sorted order, with no ranking or embeddings, so the same disk state gives the same preamble; on a render error, abort visibly.

## Sources
- notes/items/liao-gg-blog-agents-dont-need-memory.md: operator's preamble loader and pi adapter
- sources/repos/aerovato__operator-memory.md: packages/core/src/preamble.ts; if any memory partition fails to load, no memory is injected and a diagnostic says to repair only the reported failures and start a fresh session; only the main index body is injected

## History
- 2026-11-16 b61: created from Liao's agent-memory post
- 2026-11-17 b110: Sources line from the operator-memory repo study
