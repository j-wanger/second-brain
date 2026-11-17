---
name: Offload a large tool result to a file, keeping a preview
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Write tool results over 20,000 tokens, and human messages over 50,000, to files, and replace them in context with a path plus a head-and-tail preview.

## Sources
- notes/items/gh-langchain-ai-deepagents.md: middleware/filesystem.py, a 4 chars per token estimate; binary content stored by SHA-256; unmeasured

## History
- 2026-11-16 b60: created from the Deep Agents repo study
