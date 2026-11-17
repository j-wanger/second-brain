---
name: Keep a guard's decision core runtime-neutral, with one adapter per runtime
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
To run a guard under a second agent runtime, keep its decision logic runtime-neutral and write a thin adapter per runtime that maps tool names, input shapes and environment, rather than relying on shared hook event names.

## Sources
- notes/items/learn-chatgpt-com-docs-hooks.md: the note's lesson from checking real guards against Codex's hook source (inferred, not run)

## History
- 2026-11-17 b85: created from the Codex hooks study
