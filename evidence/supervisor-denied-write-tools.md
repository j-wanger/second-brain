---
name: Hold a no-solutions supervisor by denying it write tools
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
A supervisor that must not do the work itself runs with agent-spawn, write and edit tools disallowed: it can read files and run evals, and its only output is a config block.

## Sources
- notes/items/gh-caoshiyi-eat.md: EAT supervisor is claude --print with Agent,Write,Edit,NotebookEdit disallowed

## History
- 2026-11-16 b53: created from EAT
