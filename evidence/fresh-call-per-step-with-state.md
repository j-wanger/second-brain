---
name: Run each step as a fresh call given only the current state
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Run each step as one fresh single-turn call that sees the query, the current state as JSON and the visible tools, with no conversation history kept.

## Sources
- notes/items/arxiv-org-abs-2606-06284.md: build_user_text in the CMTF runner; success stayed high on a synthetic benchmark with an oracle goal

## History
- 2026-11-17 b84: created from the causal minimal tool filtering paper
