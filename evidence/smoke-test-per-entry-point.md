---
name: Smoke-test each real entry point for its started line
kind: technique
attached_to:
  - {to: run-the-change-to-verify, as: technique}
---
Add one short test per real entry point (each command) that runs it and checks it prints its started line, since a green suite after a refactor does not prove the refactored path runs.

## Sources
- notes/items/gh-xpropel-pi-remote.md: the note's proposal after the startup-throw incident (inferred, not built)

## History
- 2026-11-17 b85: created from Pi-Remote
