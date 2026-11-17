---
name: Injecting the plan before every tool call cost about 90 tokens a call
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Injecting a plan view before every tool call cost about 90 tokens per tool call plus 330 per turn; the authors dropped it themselves in autonomous mode.

## Sources
- notes/items/gh-othmanadi-planning-with-files.md: planning-with-files per-tool injection default

## History
- 2026-11-16 b62: created, from the planning-with-files repo
