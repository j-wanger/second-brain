---
name: Better tools raised precision but not recall of reference finding
kind: finding
attached_to:
  - {to: completeness-query-before-work, as: evidence+}
---
On finding every call site, a language server raised precision to 1.00, but recall stayed at about 0.66 in every arm; the agent's own thoroughness, not the tool, set the ceiling.

## Sources
- notes/items/arxiv-org-abs-2608-13568.md: reference tasks scored by F1 against pyright; small N, no significance tests
- sources/repos/Poytr1__lsp-vs-grep-token-study.md: the repo's paper; F1 0.778 against 0.706 for 19% more tokens; with free choice, semantic-tool use rose to 45-57% on this task

## History
- 2026-11-16 b30: created from the LSP-versus-grep study
- 2026-11-17 b102: Sources line from the LSP-vs-grep repo study (paper already stored)
