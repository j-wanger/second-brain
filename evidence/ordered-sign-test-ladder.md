---
name: Compare variants by sign tests over ordered criteria
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Compare two variants task by task with exact sign tests over criteria in a fixed order: pass rate, then failed edits, steps and tokens. The first criterion with p < 0.05 decides; no weighted sum is formed.

## Sources
- notes/items/nullprogram-com-blog-2026-10-31.md: Prospero evalsign and evalverdict; read, not run

## History
- 2026-11-16 b24: created from Prospero
