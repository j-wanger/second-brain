---
name: Self-repair mostly fixed near-miss bugs
status: dropped
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Bugs fixed by test-driven self-repair were mostly near misses: output mismatches made up 62-69 percent of fixes and runtime errors the rest, such as missing filter conditions or joins in SQL.

## Sources
- notes/items/arxiv-org-abs-2304-05128.md: Table 4

## History
- 2026-11-16 b49: created from Self-Debugging
- 2026-11-16 f-b49: dropped (verifier b49, log 7291): does not support self-correction-needs-external-signal
