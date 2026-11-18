---
name: Capture the agent's diff in a finally block under an inner timeout
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Capture the agent's patch in a finally block, untracked files included (add all, diff the index, reset), and wrap the agent in a timeout shorter than the budget, so a stalled run still yields partial work to grade.

## Sources
- notes/items/gh-scaleapi-swe-bench-pro-os.md: SWE-bench Pro's locked agent wrappers; the Codex wrapper's timeout is the budget minus 60 s; unmeasured
- sources/repos/scaleapi__SWE-bench_Pro-os.md: repo study, locked wrappers: git add -A and git diff --cached in a finally block; replay falls back from git apply to 3-way to fuzzy patch; unmeasured

## History
- 2026-11-16 b23: created from SWE-bench Pro
- 2026-11-18 b154: Sources line from the SWE-bench Pro repo study; statement unchanged
