---
name: Grader calibration caught bugs that would have read as agent differences
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: attribute-by-run-boundary, as: evidence+}
---
In 48 runs of two execution backends with the same model, there was no functional difference; calibration first caught a HOME mismatch and a grader bug (a missing strip on git output) that would have read as agent differences.

## Sources
- notes/items/arxiv-org-abs-2611-06946.md: E1; only two backends of one agent family, so it does not show verification matters more than the harness

## History
- 2026-11-16 b34: created from the software-factory boundary study
