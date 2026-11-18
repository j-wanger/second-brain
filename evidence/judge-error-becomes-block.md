---
name: A sectioned judge prompt whose missing reply or error blocks the edit
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Build the edit judge's prompt from fixed sections (rules, file-type rules, the edit diff, last test output, the agent's todo list, lint), and turn a missing reply or a model error into a block.

## Sources
- notes/items/gh-nizos-tdd-guard.md: src/validation/context/context.ts and validator.ts; no accuracy numbers for the judge, each call up to 60 s
- sources/repos/nizos__tdd-guard.md: src/validation/context/context.ts section list

## History
- 2026-11-16 b53: created from TDD Guard
- 2026-11-18 b144: Sources line from the TDD Guard repo
