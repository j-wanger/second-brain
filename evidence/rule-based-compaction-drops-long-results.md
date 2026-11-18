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
- 2026-11-18 b144: Sources line added from the CliffCompaction repo
- 2026-11-18 f-b144: nguyenvuthientrang__cliffcompaction line removed (verifier b144, log 19428): the b81 paper-note line already cites the same CliffCompaction files; a paper and its own repo, or a second study of one repository, is not a second source
