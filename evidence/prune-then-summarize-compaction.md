---
name: Prune old tool output with no model, then summarize the rest
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Near the window limit, first replace tool results past the newest 40k tokens of tool output with a line saying where the full output is, if that saves 20k tokens; only then summarize older messages, keeping the newest 20k verbatim.

## Sources
- sources/repos/skeeto__prospero.md: src/compact.cpp; triggers at the window less max(15%, 16384) tokens; the summary updates the previous one and ends with files read and written; unmeasured

## History
- 2026-11-18 b156: created from the Prospero repo study
