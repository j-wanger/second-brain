---
name: Weak agent suites were small, missed input combinations and checked shape
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Weak agent-written suites were smaller than reference suites (one about 5x smaller), missed input combinations the spec named, and checked output shape instead of content.

## Sources
- notes/items/gh-eth-sri-testsuitebench.md: paper A.6 examples: one file tested where the spec says many; a completion test that checks only length

## History
- 2026-11-16 b27: created from TestSuiteBench
