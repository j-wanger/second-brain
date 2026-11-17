---
name: Trim context in steps so the prompt cache survives most turns
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Mask old output in steps rather than every turn, so the cached prompt prefix is not broken on each turn.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: polling option of LastNObservations

## History
- 2026-11-16 b50: created from The Complexity Trap
