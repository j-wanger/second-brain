---
name: Route each tool output to a compressor made for its kind
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Pick a compressor for each tool output by content type: JSON arrays, code, logs and prose each get their own.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: content_router.py; code goes to an AST compressor, prose to a small model; read, not run

## History
- 2026-11-16 b60: created from the Headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
