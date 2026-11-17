---
name: Rebuild a short prompt each retry instead of growing a transcript
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Each retry sends a fresh two-message prompt holding the last code, the execution error, the game state, the task and the critic's critique, rather than carrying a growing transcript.

## Sources
- notes/items/arxiv-org-abs-2305-16291.md: section 2.3, step()

## History
- 2026-11-16 b49: created from Voyager
