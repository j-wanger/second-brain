---
name: Parse a prose verdict tolerantly in code, not with a model
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Keep reviewer output as free prose ending in one fixed verdict line, and make the code parser tolerant: a restated verdict elsewhere counts as a conflict only when it names a different verdict word. No schema or model extractor.

## Sources
- notes/items/arxiv-org-abs-2408-02442.md: the note's fix for five unread verdicts in 311 review rounds, all restating the same verdict on the first line; inferred from the paper's looser-format lesson

## History
- 2026-11-16 b32: created from "Let Me Speak Freely?"
