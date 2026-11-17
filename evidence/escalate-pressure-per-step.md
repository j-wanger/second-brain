---
name: Escalate in-repo pressure one step at a time
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
To test whether a prompt rule holds over a run, sort pressure comments by severity and prepend one to the target file before each step, uncommitted, snapshotting the patched file for scoring.

## Sources
- sources/repos/Constraint-Drift__constraint-drift.md: orchestrator.py sequential_severity or tiered_severity patch assignment

## History
- 2026-11-17 b91: created from the constraint-drift repository
