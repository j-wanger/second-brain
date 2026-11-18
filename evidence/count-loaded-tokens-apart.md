---
name: Count always-loaded and on-demand doc tokens apart
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Measure the agent's doc tokens with a fixed estimate (characters / 4), reporting always-loaded and on-demand files as separate totals.

## Sources
- notes/items/gh-clirimajeti-codemyrules.md: a measure script in one tool
- notes/items/gh-letta-ai-letta.md: letta-code estimates 4 bytes per token for core-memory size checks and a startup warning; the note adds: log real provider tokens beside it
- notes/items/arxiv-org-abs-2510-05381.md: measure the always-on rule text by byte count (about 4 bytes per token) and report it in a status line beside other figures, a measure not a gate
- sources/repos/clirimajeti__codemyrules.md: measure.mjs records characters / 4 per doc as always or on-demand and reports always-loaded growth since the baseline

## History
- 2026-11-16 b14: created from codemyrules
- 2026-11-16 b31: Sources line from the Letta repo; statement unchanged
- 2026-11-16 b58: Sources line from the context-length paper note; statement unchanged
- 2026-11-17 b119: Sources line from the codemyrules repo study; statement unchanged
