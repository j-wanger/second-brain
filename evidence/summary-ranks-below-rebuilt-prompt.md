---
name: Rebuild the system prompt every call; the summary enters as labelled state
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Rebuild the system prompt from config on every call and never summarize it; insert the compaction summary as a tagged user message with a line saying it cannot override higher instructions.

## Sources
- notes/items/gh-omnara-ai-omnara.md: internal/modelcontext/checkpoint_projection.go

## History
- 2026-11-16 b37: created from Omnara
