---
name: Audit the tasks every model reliably fails
aliases: [targeted fairness review]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Instead of auditing a whole benchmark, take the tasks the model fails reliably and have several reviewers compare plausible correct implementations against what the tests expect; defective tests concentrate there.

## Sources
- notes/items/latent-space-reading-end-swe-bench-verified.md: 138 failed tasks, each reviewed by at least six more engineers; the note's cheap form sends a planted bug no variant catches to one human look

## History
- 2026-11-16 b9: created from the SWE-bench Verified retirement writeup
