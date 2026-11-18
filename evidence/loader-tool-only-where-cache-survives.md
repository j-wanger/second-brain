---
name: Declare a small loader tool only where adding tools keeps the cache
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Declare a tiny loader tool instead of a large tool schema, adding the full tool when called, only on models that accept mid-conversation tool additions without missing the prompt cache; elsewhere declare the full tool up front.

## Sources
- sources/repos/nicobailon__pi-subagents.md: src/extension/tool-activation.ts (subagents_enable loader)

## History
- 2026-11-18 b144: created from the pi-subagents repo
