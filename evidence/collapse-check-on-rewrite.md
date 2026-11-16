---
name: Flag a rewrite much shorter than its parent or missing its specifics
kind: technique
attached_to:
  - {to: append-only-memory, as: technique}
---
Reject or flag a model-rewritten prompt or context that is much shorter than its parent or drops named specifics, using a deterministic length and token-overlap check.

## Sources
- notes/items/arxiv-org-abs-2510-04618.md: the note's proposal against the brevity bias and collapse ACE names; unmeasured

## History
- 2026-11-16 b29: created from ACE
