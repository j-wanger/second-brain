---
status: dropped
dropped_why: "verifier b85, log 12868: secret values written to disk by a non-agent command queue do not support agent-inherits-ambient-capabilities, whose claim is capabilities with no value in view; no idea covers secrets at rest (store_gap)"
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
- 2026-11-17 f-b85: dropped (verifier b85, log 12868): pueue writes the secret values themselves to state.json in a non-agent queue, a secrets-at-rest point, not capabilities with no value in view; no idea covers secrets written to disk, and lint allows no unattached finding
