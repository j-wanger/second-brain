---
name: A replay-trace oracle checks that refactoring kept behaviour
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Beside a structure score the agent optimises, run a behaviour oracle as a pre-commit hook: replay recorded traces and compare the state hash frame by frame, so a score gain cannot come from changed behaviour.

## Sources
- notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md: unpublished harness; relies on deterministic rollback state, which most legacy code lacks

## History
- 2026-11-16 b34: created from the CodeScene refactoring case
