---
name: Ports to one harness framework matched the originals in its own parity runs
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In nine benchmark ports to one harness framework, its own parity runs with the same agent and model scored close on both sides, such as 35.7 vs 36.3, 55.28% vs 56.10% and 58.00% vs 57.89%; one needed an adapter patch.

## Sources
- sources/repos/harbor-framework__harbor.md: adapter READMEs; mostly 3 to 6 runs, some on cost-saving subsets; per-run scores varied up to 10 points; SWE-bench Verified (0.563 vs 0.545) has as original one leaderboard export whose agent version is ambiguous (collection mini-v2.0.0, metadata 2.1.0), not a pinned-agent rerun

## History
- 2026-11-23 b179: created from Harbor note items 23-34 (measurement lens)
- 2026-11-23 f-b179: verifier b179: narrowed to the nine direct same-agent comparisons (items 23-25, 29-34); the regrade-only item 26 moved to ported-grader-matched-on-same-outputs and the chained items 27-28 to chained-port-parity-changed-model; name says self-reported parity; Sources notes the SWE-bench Verified export caveat
