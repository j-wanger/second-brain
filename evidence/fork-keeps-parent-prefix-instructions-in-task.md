---
name: A fork keeps the parent's prefix and gets its role in the task
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
A forked child sends the parent's system prompt and tool list unchanged and gets its own role, callable tools and boundary in an instructions block opening its task message, so its first request reuses the parent's prompt cache.

## Sources
- sources/repos/nicobailon__pi-subagents.md: src/runs/shared/subagent-prompt-runtime.ts; calls to a parent-only tool fail

## History
- 2026-11-18 b144: created from the pi-subagents repo
