---
name: Return check errors to the same session for a fixed number of rounds
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a model's structured output fails a check, send the errors back to the same session as a correction, at most 2 rounds, and have the tool deliver any unread material into the next round.

## Sources
- notes/items/gh-openqodex-openqodex.md: correction rounds in one pre-push reviewer; read, not run

## History
- 2026-11-16 b14: created from OpenQodex
