---
name: Gate conditions are true, false or unknown, and unknown blocks
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Evaluate each job condition as true, false or unknown: false means the job is not required, unknown blocks the pass and is never read as false, and a skipped group never counts as success.

## Sources
- notes/items/arxiv-org-abs-2610-39241.md: sections 3.2 and 3.3

## History
- 2026-11-16 b43: created from Omission-Safe Conditional Contracts
