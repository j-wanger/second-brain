---
name: Measure context fill from the last model call's input
kind: technique
attached_to:
  - {to: one-fullness-measure-for-context-actions, as: technique}
---
Measure how full the context window is as the input side of the last model call, cache reads and writes included, never a turn or session total, which sums every request.

## Sources
- sources/repos/mattpocock__sandcastle.md: src/ContextWindow.ts and ADR 0023; one agent's turn total showed 175k when the last request was about 32k

## History
- 2026-11-18 b139: created from the Sandcastle repo study
