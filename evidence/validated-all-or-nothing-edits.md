---
name: An edit tool validates each edit before writing and applies batches whole
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
An entity-level edit tool validates every edit before writing, refuses one that breaks the parse or quietly renames an entity, applies a batch all or nothing, and can run a test command in the same call.

## Sources
- sources/repos/Ataraxy-Labs__weave.md: weave MCP edit tool; disk errors may still leave partial writes (unmeasured)

## History
- 2026-11-17 b88: created from the weave repo copy
