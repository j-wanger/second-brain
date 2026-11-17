---
name: Bind mutant workspaces to threads and switch off module caches
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When running mutants in parallel by swapping files, bind each worker's workspace to its thread, not a task index, and disable bytecode or module caches, so a shared workspace or stale cache cannot run the wrong mutant.

## Sources
- notes/items/gh-chenyi6758-source-mutest.md: runner.py; a code comment records that binding by task index let two tasks share a workspace

## History
- 2026-11-17 b70: created from mutest
