---
name: "Split a generated test's false alarm into bad input or bad oracle"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run generated tests on known-correct programs and label each false positive as an invalid input or a wrong oracle, since the two causes come from different methods.

## Sources
- notes/items/arxiv-org-abs-2404-10304.md: RQ2

## History
- 2026-11-16 b55: created, from the TrickCatcher paper note
