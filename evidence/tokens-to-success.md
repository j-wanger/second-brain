---
name: Report tokens per verified success beside the success rate
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Report tokens-to-success: tokens averaged over verified successful rollouts only, always beside the success rate.

## Sources
- notes/items/arxiv-org-abs-2608-13568.md: section 3; the note found the study's own input-token logging broken
- sources/repos/Poytr1__lsp-vs-grep-token-study.md: the paper in the repo states the headline is always the pair of success rate and tokens-to-success, undefined when success is zero

## History
- 2026-11-16 b30: created from the LSP-versus-grep study
- 2026-11-17 b102: Sources line from the LSP-vs-grep repo study (paper already stored)
