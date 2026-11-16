---
name: Identify a run environment by one hash of its full definition
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Name each execution environment by a SHA-256 over its full definition: host platform, runtime binary digest, guest platform, kernel and boot inputs, isolation mechanism, snapshot format. Installing an environment never authorizes running it; a trusted catalog must admit the reference.

## Sources
- notes/items/gh-perplexityai-space.md: docs/execution-environments.md; the note proposes storing one such reference per run and comparing runs only when references match

## History
- 2026-11-16 b23: created from SPACE
