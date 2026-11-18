---
name: Keep the tool definitions a session already declared
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Record each tool definition and prompt section a session declared and keep sending those, even after an upgrade or edited description; only a session that never declared a tool gets the current definition, so the cache holds.

## Sources
- sources/repos/nicobailon__pi-subagents.md: src/extension/declaration-pinning.ts

## History
- 2026-11-18 b144: created from the pi-subagents repo
