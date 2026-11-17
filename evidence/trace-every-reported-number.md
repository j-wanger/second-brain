---
name: Trace every number in a write-up to the results files
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
A script checks that every number in a results write-up comes from the results files, skipping code spans, dates, versions and an allow-list; it prints every number it could not trace and exits 1 if there are any.

## Sources
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: scripts/check_numbers.py

## History
- 2026-11-17 b89: created from agent-trace-integrity repo note
