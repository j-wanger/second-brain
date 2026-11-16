---
name: Veto a final answer after code edits with no fresh verification
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
At stop, veto the agent's final answer when the turn edited code without fresh verification evidence; skip prose-only edits and stop nudging after two attempts.

## Sources
- notes/items/arxiv-org-abs-2609-00006.md: Hermes agent/verification_stop.py, read by the note; default off; a targeted pass satisfies it, so tests outside the change are not forced

## History
- 2026-11-16 b33: created from the Harness Engineering source study
