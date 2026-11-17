---
name: Measure the import graph before encoding architecture rules
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Before writing architecture rules as checks, have the agent build the folder-to-folder import graph with grep, propose element types with evidence and counts, get human sign-off, then write the config.

## Sources
- notes/items/gh-javierbrea-eslint-plugin-boundaries.md: the repo's boundaries-architect skill; no measurement

## History
- 2026-11-17 b70: created from eslint-plugin-boundaries
