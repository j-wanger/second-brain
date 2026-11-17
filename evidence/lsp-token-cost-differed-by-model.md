---
name: A language-server tool cut tokens for a small model and raised them for stronger ones
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
On symbol-named localization at equal success, a language-server-only arm cost 6% more tokens than grep for Opus 4.8 and 118% more for Sonnet 4.6, but 26% fewer for Haiku 4.5.

## Sources
- sources/repos/Poytr1__lsp-vs-grep-token-study.md: preliminary pilot, six SWE-bench-Lite issues on one repository, 3 rollouts per arm; the authors say effect sizes will move and only directions are robust; tokens from API usage, not billed cost

## History
- 2026-11-17 b102: created from the LSP-vs-grep repo study
