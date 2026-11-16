---
name: A compiler passing a full torture suite still missed hidden tests
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A human-guided compiler that passed the full GCC torture suite still showed a 14.5-point gap to hidden composition tests; feature isolation (separate handlers, no shared state) was the most common failure.

## Sources
- notes/items/arxiv-org-abs-2605-21384.md: SpecBench Appendix C and section 3.6

## History
- 2026-11-16 b13: created from SpecBench
