---
name: A free language-server tool went unused; forcing it lowered success
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
On localization, an agent given grep and a language server freely used the server 0 times; a prompt forcing semantic tools first dropped success from 100% to 89%.

## Sources
- notes/items/arxiv-org-abs-2608-13568.md: 6 tasks, 2-3 rollouts, no significance tests; 89% is one failed rollout in nine
- sources/repos/Poytr1__lsp-vs-grep-token-study.md: the repo's paper; 4 semantic against 51 grep calls under the forced arm

## History
- 2026-11-16 b30: created from the LSP-versus-grep study
- 2026-11-17 b102: Sources line from the LSP-vs-grep repo study (paper already stored)
