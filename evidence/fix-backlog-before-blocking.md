---
name: Fix every existing case before a check starts blocking
aliases: [ratchet]
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Before a check becomes blocking, run it over the whole codebase, generate fixes and land them; only then enable it, so it blocks new cases instead of everyone's old ones.

## Sources
- notes/items/doi-org-10-1145-3188720.md: the ratchet used before a check becomes a compiler error
- notes/items/gh-factory-ai-eslint-plugin.md: a new rule starts as a warning and becomes an error once the codebase is clean of it; how old cases get fixed is not stated

## History
- 2026-11-16 b11: created from the Google static analysis study
- 2026-11-16 b36: Sources line from Factory's lint plugin
