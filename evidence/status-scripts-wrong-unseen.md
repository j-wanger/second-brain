---
name: Deterministic status scripts read as wrong, and the validator never failed
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: guard-fails-closed, as: evidence+}
---
Read in code, a project tool's next-task script never marked a task with dependencies ready even after they closed, its blocked script listed every task with dependencies, and its validator always exited 0.

## Sources
- notes/items/gh-automazeio-ccpm.md: CCPM next.sh, blocked.sh and validate.sh; found by reading the code, not running it

## History
- 2026-11-17 b73: created from the CCPM repo study; deterministic helpers print plausible answers unchecked
