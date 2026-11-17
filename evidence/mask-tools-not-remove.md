---
name: Mask tools by constrained decoding instead of removing them mid-task
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
  - {to: tool-interface-is-context, as: technique}
---
Never add or remove tool definitions mid-task; restrict choice by constrained decoding instead: response prefill sets auto, required or specified call modes, and shared tool-name prefixes let one prefill limit the agent to a tool group.

## Sources
- notes/items/manus-im-blog-context-engineering-for-ai-agents-lessons-from-building-manus.md: mask, don't remove; removal breaks the cache and leaves earlier calls pointing at undefined tools; no ablation

## History
- 2026-11-16 b61: created from Manus's context-engineering post
