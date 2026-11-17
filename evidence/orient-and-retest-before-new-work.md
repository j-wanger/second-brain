---
name: Orient from files and re-test passing features before new work
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
Each fresh session runs a fixed routine first: list the directory, read the spec, the feature list head, the progress file and git log, start the app, and re-test one or two passing core features before new work.

## Sources
- notes/items/anthropic-com-engineering-effective-harnesses-for-long-running-agents.md: ten fixed steps in the coding prompt

## History
- 2026-11-16 b49: created from Anthropic's long-running harness post
