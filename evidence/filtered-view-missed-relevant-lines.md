---
name: A filtered file view missed about 6% of relevant lines
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence-}
---
A small-model file viewer that returns only query-relevant line ranges had recall 0.94, missing about 6% of relevant lines, which can include the lines holding a bug.

## Sources
- notes/items/arxiv-org-abs-2604-26102.md: SWE-Edit; the viewer returned 39.7% of requested lines

## History
- 2026-11-16 b51: created from SWE-Edit
