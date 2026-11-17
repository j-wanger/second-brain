---
name: Compact without a model call by dropping long tool results
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Compact without a model call: drop tool results over 500 characters, keep shorter ones verbatim, cut tool calls to one-line signatures of at most 150 characters, and leave the system prompt, task and last 3 turns untouched.

## Sources
- notes/items/arxiv-org-abs-2609-26779.md: section 2.2, dialects/anthropic.py, config.py; the constants were chosen, not tuned

## History
- 2026-11-17 b81: created from CliffCompaction
