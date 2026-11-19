---
status: dropped
name: Deterministic status scripts read as wrong, and the validator never failed
kind: finding
attached_to: []
---
Read in code, a project tool's next-task script never marked a task with dependencies ready even after they closed, its blocked script listed every task with dependencies, and its validator always exited 0.

## Sources
- notes/items/gh-automazeio-ccpm.md: CCPM next.sh, blocked.sh and validate.sh; found by reading the code, not running it

## History
- 2026-11-17 b73: created from the CCPM repo study; deterministic helpers print plausible answers unchecked
- 2026-11-17 f-b73: dropped (verifier b73, log 11210): guard-fails-closed covers a guard that cannot read its input, and check-the-scoring-instrument covers grading, logging, replay and cost code, not project status helpers; no idea says deterministic helpers need their own tests (store_gap)
- 2026-11-19 b169: moved from check-the-scoring-instrument to guard-fails-closed (consolidation): a validator that always exits 0 passes every case it should block; these are project status scripts, not scoring code
- 2026-11-19 f-b169: verifier b169 (log 22689): b169 re-attachment undone: the item stays dropped as f-b73 ruled (a validator that always exits 0 is a plain bug, not a guard that cannot read its input); store_gap kept: no idea says deterministic helpers need their own tests
