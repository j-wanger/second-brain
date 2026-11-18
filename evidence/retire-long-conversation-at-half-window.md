---
name: Retire a long-lived helper conversation at half its window
status: dropped
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Retire a long-lived summarizer conversation proactively at half the model's context window, assume a 131,072-token window when it is unknown, and keep the reactive overflow path as a net.

## Sources
- sources/repos/thedotmack__claude-mem.md: src/shared/observer-recycle.ts and context-window.ts; 400k characters for 200k models; the new generation continues from the observations already written (unmeasured)

## History
- 2026-11-18 b159: created from the claude-mem repo study
- 2026-11-18 f-b159: dropped (verifier b159, log 21186): window-fraction-trigger-conservative-fallback already states the technique (a share of the real window, a conservative fallback when unknown); the claude-mem line moved there as a Sources line
