---
name: Count always-loaded and on-demand doc tokens apart
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Measure the agent's doc tokens with a fixed estimate (characters / 4), reporting always-loaded and on-demand files as separate totals.

## Sources
- notes/items/gh-clirimajeti-codemyrules.md: a measure script in one tool

## History
- 2026-11-16 b14: created from codemyrules
