---
name: Split each failure into own work and inherited
kind: technique
attached_to:
  - {to: own-unchecked-output-compounds, as: technique}
---
In a multi-step run, treat a defect as a set of failing test ids, open until all pass; a new failing id in no open defect is the current step's own work, and the rest is inherited.

## Sources
- notes/items/arxiv-org-abs-2611-02207.md: grader/signatures.py (88 lines)

## History
- 2026-11-16 b52: created from BOBA
