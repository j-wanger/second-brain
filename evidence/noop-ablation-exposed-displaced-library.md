---
name: Stubbing the library left displaced runs green
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
With the library's state method stubbed to a no-op, all 12 runs whose demo inlined its own copy stayed green, while all 3 controls whose demo called the library dropped, for example 29 of 29 to 17 of 29.

## Sources
- notes/items/arxiv-org-abs-2606-28430.md: Building to the Test, Appendix H

## History
- 2026-11-16 b51: created from Building to the Test
