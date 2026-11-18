---
name: Test memory updates by grading against a contradicting fact
kind: technique
attached_to:
  - {to: evaluate-memory-over-time, as: technique}
---
To test memory updates, preload a fact in a memory block, send a contradicting fact, reset the history, then grade against the contradicting answer, so the agent passes only if it rewrote its memory.

## Sources
- sources/repos/letta-ai__letta-leaderboard.md: leaderboard/letta_bench/letta_bench_benchmark.py (unmeasured)

## History
- 2026-11-18 b138: created from the letta-leaderboard repo study
