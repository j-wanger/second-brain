---
name: Skip re-injecting a view that has not changed this session
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before a tool call, skip re-injecting the plan view when it has not changed this session, to save per-call tokens.

## Sources
- notes/items/gh-othmanadi-planning-with-files.md: planning-with-files since v3.24
- sources/repos/OthmanAdi__planning-with-files.md: later repo study; injection depth also varies by hook event: full plan head and progress once per user prompt, only the first 30 plan lines before tools; unmeasured

## History
- 2026-11-16 b62: created, from the planning-with-files repo
- 2026-11-17 b101: Sources line from the planning-with-files repo study
