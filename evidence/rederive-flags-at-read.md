---
name: Re-derive a stored flag from its source at every read
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Recompute a derived flag, such as whether a span was verified, from the source each time it is read instead of trusting the stored value.

## Sources
- notes/items/arxiv-org-abs-2611-07238.md: adopted because stored derived values disagreed twice; no wider measurement

## History
- 2026-11-16 b20: created from the token-waste paper
