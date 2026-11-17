---
name: Language-server queries silently returned partial references
kind: finding
attached_to:
  - {to: tool-output-states-its-limits, as: evidence+}
---
One language server returned about a third of cross-file references, and a cold query at a definition in another returned 1 result until every file was opened, with nothing marking either as partial.

## Sources
- notes/items/arxiv-org-abs-2608-13568.md: jedi and pyright (warmup_references); a warmed index took about 15 s per episode
- sources/repos/Poytr1__lsp-vs-grep-token-study.md: the repo's paper; 1 to 14 results once all files were opened, a 40 s wait did not help; the warmup's effect is the finding language-server-warmup-cut-turns

## History
- 2026-11-16 b30: created from the LSP-versus-grep study
- 2026-11-17 b102: Sources line from the LSP-vs-grep repo study (paper already stored)
- 2026-11-17 f-b102: LSP-vs-grep repo Sources line keeps the partial-reference facts only (verifier b102, log 14686); the warmup's measured effect moved to its own finding
