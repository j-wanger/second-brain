---
name: Zero a task that breaks a test that passed before
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Before grading, revert any test files the patch touched; then zero the task if any test from the stored list of base passes no longer passes, and report the score without the gate beside it.

## Sources
- notes/items/gh-facebookresearch-swe-sweep.md: tests/shared/swesweep_grade.py and scoring.py
- notes/items/gh-microsoft-debug-gym.md: debug-gym checks test files out fresh, applies hidden tests, runs, checks out again
- notes/items/gh-microsoft-debug-gym.md: swe_smith.py scores fail-to-pass passes, zero if any pass-to-pass broke; a missing one is an error
- notes/items/gh-multi-swe-bench-multi-swe-bench.md: stored base and test-patch logs are reused, and a patch resolves only if every stored p2p, f2p, s2p and n2p test lands in its bucket again

## History
- 2026-11-16 b21: created from SWE-sweep
- 2026-11-16 b28: Sources line added, from debug-gym (test reset)
- 2026-11-16 b28: Sources line added, second line from debug-gym (zero on regression)
- 2026-11-17 b68: Sources line from Multi-SWE-bench
- 2026-11-17 b125: Sources line added from the SWE-sweep repo study
- 2026-11-17 f-b125: verifier b125 (log 17336): SWE-sweep repo Sources line removed; the SWE-sweep note line already cites swesweep_grade.py and scoring.py
- 2026-11-18 b143: Sources line from the Multi-SWE-bench repo study
- 2026-11-18 f-b143: multi-swe-bench__multi-swe-bench line removed (verifier b143, log 19350): the same repository's same claim is already cited on this item (gh-multi-swe-bench-multi-swe-bench)
