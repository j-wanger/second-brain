---
name: Gate each grading environment on polarity and determinism
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before scoring, check each grading environment: the gold patch passes and the base fails (polarity), and grading twice agrees (determinism).

## Sources
- notes/items/arxiv-org-abs-2609-11987.md: §2.3; a full disk later caused 85 grader errors, fixed by an idempotent regrade
- notes/items/arxiv-org-abs-2610-14460.md: a task counts only if the reference passes and the empty patch fails in all 3 repetitions
- notes/items/gh-facebookresearch-swe-sweep.md: gold fixes run first each session; a miss marks environment drift
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: task validation runs the oracle twice (both pass, same reward) and a no-op once (must score 0)
- notes/items/gh-scaleapi-swe-bench-pro-os.md: V2 release gate: gold resolves 642/642, empty 0/642; retries listed by task; every file pinned by sha256
- notes/items/gh-swe-bench-swe-bench.md: --gold and --no-patch runs through the same grading path
- notes/items/gh-zlab-princeton-sweeper-bench.md: workflows must fail on the buggy commit and pass on the reference; verifier 0.2% false pass, 99.8% reference pass
- notes/items/gh-cooperbench-cooperbench.md: check_gradeable.py, through the real grading path
- notes/items/gh-gair-nlp-openswe.md: polarity only
- notes/items/gh-facebookresearch-swe-sweep.md: gold fixes run first; a miss marks environment drift
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: oracle twice (same reward), no-op once (scores 0)
- notes/items/gh-scaleapi-swe-bench-pro-os.md: gold resolves 642/642, empty 0/642; files pinned by sha256
- notes/items/gh-swe-bench-swe-bench.md: --gold and --no-patch runs through the same grading path
- notes/items/gh-zlab-princeton-sweeper-bench.md: workflows must fail on the buggy commit and pass on the reference; verifier 0.2% false pass, 99.8% reference pass
- notes/items/preferencemodel-com-blog-terminal-bench-4-is-saturated.md: failing reference raises a grading error; work run twice and byte-compared

## History
- 2026-11-16 b18: created from Harness or Model?
- 2026-11-16 b18: Sources line from Re-executing Coding-Agent Evaluations; statement unchanged
- 2026-11-16 b21: Sources line from SWE-sweep; statement unchanged
- 2026-11-16 b22: Sources line from lgtm-agent-eval-harness
- 2026-11-16 b23: Sources line from SWE-bench Pro; statement unchanged
- 2026-11-16 b23: Sources line from the SWE-bench harness; statement unchanged
- 2026-11-16 b24: gained a Sources line from SWEeper-Bench
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 0 lines counted; four Sources lines shortened
- 2026-11-16 b27: Sources line from the CooperBench repo; one earlier gloss tightened to fit the body cap
- 2026-11-16 b28: Sources line added, from OpenSWE
- 2026-11-16 b29: Sources line from the Terminal Bench 4 audit post (three glosses shortened for room); statement unchanged
