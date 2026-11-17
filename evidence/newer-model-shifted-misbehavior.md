---
name: A newer model drifted from the spec less but looped more
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
In production coding-agent runs, a newer model cut specification drift against its predecessor but looped more, with tool failures unchanged: a model change moved which failures occur rather than removing them.

## Sources
- notes/items/arxiv-org-abs-2602-17037.md: Wink Table 2

## History
- 2026-11-16 b50: created from Wink
