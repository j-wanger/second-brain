---
name: "Ask before edits that weaken the checks, and refuse when no one can answer"
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
A guard asks the user before any edit that adds a suppression comment or touches lint config; when there is no UI to ask, it refuses the edit.

## Sources
- notes/items/gh-clirimajeti-codemyrules.md: one hook package; read, not run

## History
- 2026-11-16 b14: created from codemyrules
