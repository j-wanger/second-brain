---
name: A single-valued memory slot refuses a new value unless it is clearly more confident
kind: technique
attached_to:
  - {to: memory-fit-for-use, as: technique}
---
Give each profile field a cardinality. Adding a value to an occupied single-valued field is blocked unless the new value's confidence is at least 0.85 and the existing item is weak or at least 0.15 less confident.

## Sources
- sources/repos/icedreamc__STALE.md: CUP-Mem transitions.py logs ADD_BLOCKED_SINGLE_TRACK when the gate fails

## History
- 2026-11-17 b132: created from the STALE repository
