---
name: The same memory record helped failing solvers and hurt passing ones
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
When a solver failed without memory and the record carried an anchor, it gained on 55.2% of pairings with no observed loss; at a 4/4 ceiling, even the frozen record lowered Resolved on 25.7%.

## Sources
- notes/items/arxiv-org-abs-2609-23570.md: results; supports exposing memory after a failure rather than always

## History
- 2026-11-16 b18: created from VibeMemBench
