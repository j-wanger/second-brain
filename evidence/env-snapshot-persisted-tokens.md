---
name: A queued task's environment snapshot put shell tokens on disk
kind: finding
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: evidence+}
---
Read in code: a command-queue daemon copies the submitting shell's whole environment into each task and serializes it as plain text into its state file, so any token in that shell lands on disk and outlives the session.

## Sources
- notes/items/gh-nukesor-pueue.md: pueue add copies the client environment; Task.envs is written into state.json

## History
- 2026-11-17 b85: created from pueue
