---
name: Many runs that hit the time ceiling still passed
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
22 of 81 runs that hit the wall-clock ceiling still passed, so correctness and completion were reported as separate endpoints; one harness hit the ceiling 32 times against 1 for the other.

## Sources
- notes/items/arxiv-org-abs-2609-11987.md: §4.4, §6; the harness that hit the ceiling more made about twice the tool calls

## History
- 2026-11-16 b18: created from Harness or Model?
