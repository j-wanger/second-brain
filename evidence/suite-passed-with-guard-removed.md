---
name: "A suite of 16 tests still passed with its guard removed"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
An agent wrote a guard plus 16 tests for it; a reviewer removed the guard and all 16 tests still passed, so the green suite proved nothing about the guard.

## Sources
- notes/items/gh-saphan-ai-proven.md: Proven's motivating case; a single anecdote

## History
- 2026-11-16 b28: created, from Proven
