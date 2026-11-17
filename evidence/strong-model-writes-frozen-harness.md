---
name: A strong model writes the harness once; a cheap model decides at runtime
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Let a strong model reason once, at development time, by writing a task-specific harness; freeze it, and let a cheap model make each runtime decision inside it.

## Sources
- notes/items/arxiv-org-abs-2610-21244.md: JevHarness; the paper finds small fast models rarely succeed in closed loops
- sources/repos/TianyuCodings__JevHarness.md: the repo README: code computes facts, the cheap judge makes fuzzy decisions, and the frozen harness runs without the authoring model

## History
- 2026-11-16 b18: created from System1-Arena
- 2026-11-17 b106: Sources line from the JevHarness repo study; statement unchanged
