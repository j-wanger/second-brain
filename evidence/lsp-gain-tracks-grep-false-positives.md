---
name: A language server helped where grep matched many wrong names
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
The language server's benefit over grep tracked grep's false-positive rate on the target name, not the language (slope about -0.49).

## Sources
- notes/items/arxiv-org-abs-2608-13568.md: small N
- sources/repos/Poytr1__lsp-vs-grep-token-study.md: on clean TypeScript remeda the F1 gain was 0 at 16% more tokens; on noisy hono (grep precision 0.51) it was 0.246 at 12% fewer; the repos differ in more than noise

## History
- 2026-11-16 b30: created from the LSP-versus-grep study
- 2026-11-17 b102: Sources line from the LSP-vs-grep repo study (paper already stored)
