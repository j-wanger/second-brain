---
name: A per-edit rule judge call cost a fraction of a cent
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A small judge checking a 13-rule rubric on one edit used 1,000 to 1,600 input tokens, cost $0.00004 to $0.00007 and took about 300 ms, about 1 s for the whole hook.

## Sources
- sources/repos/coldteadotai__abide.md: one repo's rubric on one date, direct API at the vendor's listed price

## History
- 2026-11-17 b119: created from the Abide repo study
