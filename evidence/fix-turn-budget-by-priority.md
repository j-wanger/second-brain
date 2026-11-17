---
name: Budget a fix turn by priority, cutting the original source last in line
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
For a small-window model's fix turn, keep the system prompt, first answer and fix prompt whole, in that priority, give the original source whatever input budget remains, and reserve 2000 tokens for output.

## Sources
- sources/repos/YiboWANG214__ProjectTest.md: the fix script for small-window models (unmeasured)

## History
- 2026-11-17 b108: created from the ProjectTest repo
