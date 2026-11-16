---
name: A code check that each tool text discloses its limits
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
A deterministic checker with one rule per family: a capped search states the cap and never says FULL text, a full page states the total, page estimates carry ESTIMATED, every ID carries a namespace tag.

## Sources
- notes/items/arxiv-org-abs-2610-32110.md: contract_checker.py, 162 lines; flags 40/40 warped and 0/40 disclosed but was built to match them, and confirms a disclosure is present, not true

## History
- 2026-11-16 b19: created from the formatter-overclaim paper
