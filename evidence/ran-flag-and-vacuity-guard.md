---
name: Sample only cases a check can bite, and flag whether it ran
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Sample only cases where the check can bite, such as tasks whose reference really changes the database, and give each result a ran flag so did-not-run is reported apart from passed.

## Sources
- notes/items/arxiv-org-abs-2610-16067.md: vacuity guards in the oracle audit

## History
- 2026-11-16 b18: created from When Agent Evaluation Becomes Unreliable
