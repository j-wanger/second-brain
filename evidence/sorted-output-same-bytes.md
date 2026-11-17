---
name: Make measurement scripts emit sorted output
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Have measurement scripts emit sorted output, so the same input always gives the same bytes and two runs can be compared directly.

## Sources
- notes/items/gh-zhen-bo-smell-check.md: measure_python.py and measure_ts.mjs emit sorted TSV

## History
- 2026-11-16 b57: created from smell-check
