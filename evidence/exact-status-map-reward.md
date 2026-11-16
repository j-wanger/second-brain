---
name: Reward only an exact match to the frozen status of every test
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Grade with a two-sided contract: reward 1 only when every hidden test's status, fail-to-pass and pass-to-pass alike, matches the frozen expected map exactly, and 0 when the test count differs, so deleting or skipping tests cannot pass.

## Sources
- notes/items/gh-r2e-gym-r2e-gym.md: one environment generator's reward; strict: a flaky pass-to-pass test zeroes a good run, so the note freezes only tests stable over two runs
- notes/items/gh-swe-bench-swe-bench.md: SWE-bench's two lists: resolved only when every fail-to-pass test passes and no pass-to-pass test breaks; a skipped fail-to-pass test counts as a failure

## History
- 2026-11-16 b14: created from R2E-Gym
- 2026-11-16 b23: Sources line from the SWE-bench harness; statement unchanged
