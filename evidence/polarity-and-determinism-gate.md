---
name: Gate each grading environment on polarity and determinism
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before scoring, check each grading environment: the gold patch passes and the base fails (polarity), and grading twice agrees (determinism).

## Sources
- notes/items/arxiv-org-abs-2609-11987.md: §2.3; verdicts are pass, fail, timeout or apply_error; a full disk later caused 85 grader errors, fixed by an idempotent regrade
- notes/items/arxiv-org-abs-2610-14460.md: a task counts only if the reference passes in all 3 repetitions and the empty patch fails in all 3; preregister how intermittent crashes are handled
- notes/items/gh-facebookresearch-swe-sweep.md: each grading session first runs the pristine suite with gold fixes; a miss marks environment drift, not a 0 for every agent
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: task validation runs the oracle twice (both pass, same reward) and a no-op once (must score 0)
- notes/items/gh-scaleapi-swe-bench-pro-os.md: V2 release gate: gold resolves 642/642, empty 0/642; retries listed by task; every file pinned by sha256
- notes/items/gh-swe-bench-swe-bench.md: --gold and --no-patch runs through the same grading path
- notes/items/gh-zlab-princeton-sweeper-bench.md: every target workflow must fail on the buggy commit and pass on the reference, rechecked in baseline and reference phases; verifier 0.2% false pass on buggy, 99.8% pass on reference

## History
- 2026-11-16 b18: created from Harness or Model?
- 2026-11-16 b18: Sources line from Re-executing Coding-Agent Evaluations; statement unchanged
- 2026-11-16 b21: Sources line from SWE-sweep; statement unchanged
- 2026-11-16 b22: Sources line from lgtm-agent-eval-harness
- 2026-11-16 b23: Sources line from SWE-bench Pro; statement unchanged
- 2026-11-16 b23: Sources line from the SWE-bench harness; statement unchanged
- 2026-11-16 b24: gained a Sources line from SWEeper-Bench
