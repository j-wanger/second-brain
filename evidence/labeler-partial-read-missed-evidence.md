---
name: A model labeler that read part of a view missed the evidence
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A model labeler read only the first 90 lines of one labeling view and missed a suppression at line 148; a full re-read after evaluation found it and moved one detector's precision from 5/6 to 6/6.

## Sources
- sources/repos/MykytaStel__repopilot.md: repopilot-0.25.0-holdout REPORT.md, case ih-016; one case in 98, the reconciled table is not blind

## History
- 2026-11-17 b99: created from the RepoPilot repo study
