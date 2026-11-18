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
- notes/items/gh-swe-bench-swe-bench.md: --gold and --no-patch runs through the same grading path
- notes/items/gh-zlab-princeton-sweeper-bench.md: workflows must fail on the buggy commit and pass on the reference; verifier 0.2% false pass, 99.8% reference pass
- notes/items/gh-cooperbench-cooperbench.md: check_gradeable.py, through the real grading path
- notes/items/gh-gair-nlp-openswe.md: polarity only
- notes/items/gh-facebookresearch-swe-sweep.md: gold fixes run first; a miss marks environment drift
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: oracle twice (same reward), no-op once (scores 0)
- notes/items/gh-scaleapi-swe-bench-pro-os.md: gold resolves 642/642, empty 0/642; files pinned by sha256
- notes/items/preferencemodel-com-blog-terminal-bench-4-is-saturated.md: failing reference raises a grading error; work run twice and byte-compared
- notes/items/gh-microsoft-swe-bench-live.md: gold patch run in three fresh containers, a test passes only if all three do; instances with no fail-to-pass test dropped
- sources/repos/GAIR-NLP__OpenSWE.md: the test patch alone must exit non-zero and the gold fix exit 0, read from an echoed OPENSWE_EXIT_CODE marker in the output
- sources/repos/facebookresearch__swe-sweep.md: the gold fix's visible run on the pristine tree must pass every base test; a failure is environment drift, reported as grader_failed rather than 0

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
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-17 b68: Sources line from SWE-bench-Live
- 2026-11-17 b94: Sources line from the OpenSWE repo note
- 2026-11-17 b125: Sources line added from the SWE-sweep repo study
