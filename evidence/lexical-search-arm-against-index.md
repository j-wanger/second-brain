---
name: Test a plain lexical search arm before keeping an index
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run the same questions through an index-based lookup and through plain rg over the same notes; if rg matches it, the index can be cut. Proposed, not run.

## Sources
- notes/items/docs-continue-dev-reference-deprecated-codebase.md: the note's trial design, after Continue replaced embeddings retrieval with agent-driven lexical tools

## History
- 2026-11-16 b59: created from Continue's deprecated @Codebase page
