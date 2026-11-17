---
name: The context-view gain vanished at a wide window on two of three benchmarks
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
At a 262,144-token window the same harness package's gain disappeared on two benchmarks (-0.3 pp, interval [-4.5, +3.9]) while a third kept a gain: the benefit was a context-pressure effect.

## Sources
- notes/items/arxiv-org-abs-2608-26218.md: Section 5; same single-run, not-ablated design

## History
- 2026-11-16 b54: created from Same Model, Different Harness
