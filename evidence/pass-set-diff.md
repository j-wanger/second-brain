---
name: Detect regressions as a diff of passing test sets
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
Rerun the suite at each snapshot and record newly failed = tests passing at the previous snapshot minus tests passing now, so work that was right once and later broken is counted.

## Sources
- notes/items/arxiv-org-abs-2608-00267.md: LoopsBench regression_harness.py, observation_history.jsonl; snapshots run in a second container when the diff grows past a threshold; no re-run before counting, so a flapping test counts twice
- notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md: the AHE repo keeps a 9-state per-task transition matrix between iterations and labels tasks stable pass, stable fail or unstable after 3+ iterations
- notes/items/arxiv-org-abs-2603-13428.md: SWE-Milestone tracks each pass-to-fail test forward across milestones as root, inherited, missing or healed; root causes labelled by a model judge
- notes/items/gh-skylenage-ai-swe-ci.md: SWE-CI's zero-regression compares pass counts round to round, so breaking one test while fixing another reads as no regression (the case this avoids)
- sources/repos/amazon-agi__BOBA-bench.md: a protected test failing after the step is a regression

## History
- 2026-11-16 b13: created from LoopsBench
- 2026-11-16 b21: Sources line from the AHE repo; statement unchanged
- 2026-11-16 b26: Sources line from SWE-Milestone; statement unchanged
- 2026-11-16 b53: Sources line from the SWE-CI repo
- 2026-11-17 b113: Sources line from the BOBA-bench repository; statement unchanged
