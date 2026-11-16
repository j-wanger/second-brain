---
name: Two failure categories made up most property-test misses
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
Under property-based testing, 31% of failures to find a bug were filters that discarded the trigger inputs and 31% were input generators with wrong ranges.

## Sources
- notes/items/arxiv-org-abs-2605-15229.md: PBT-Bench section 6.2

## History
- 2026-11-16 b26: created from PBT-Bench
