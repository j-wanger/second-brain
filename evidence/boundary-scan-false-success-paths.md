---
name: A boundary scan found three ways a failed review counted as complete
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
  - {to: check-the-scoring-instrument, as: evidence+}
---
A deterministic boundary scan with fake child processes found three false-success paths in a review runtime: truncated input (1% up to all but one character), a cancel arriving during reaping, and a nonzero exit with a well-formed verdict.

## Sources
- notes/items/arxiv-org-abs-2610-10961.md: Table 3, one fake-process case per boundary; after repair truncated cases report input_delivery_failed; one proprietary runtime, one developer

## History
- 2026-11-16 b34: created from the cross-provider review fault-injection study
