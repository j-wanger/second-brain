---
name: Mean success overstated repeat success by more than half
kind: finding
attached_to:
  - {to: report-repeat-success, as: evidence+}
---
On tau-bench retail, gpt-4o function calling scored about 61% pass^1 but under 25% pass^8: average success overstates how often the same task is solved every time.

## Sources
- notes/items/arxiv-org-abs-2406-12045.md: tau-bench section 5; one benchmark domain, one model shown

## History
- 2026-11-16 b13: created from tau-bench
