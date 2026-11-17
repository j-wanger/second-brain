---
name: Show each child edit a different random half of the failures
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
When expanding a candidate into several children, give each child a different random half of the failing tests; it writes one diagnosis, then a rewrite from it, so siblings explore different fixes.

## Sources
- notes/items/arxiv-org-abs-2610-15708.md: section 3.3, expansion.py; the ablation credits it with a smaller gain than callee-first ordering

## History
- 2026-11-16 b56: created from SpecForge
