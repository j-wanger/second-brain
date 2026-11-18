---
name: Wipe conversation history before asking, so only saved memory can answer
kind: technique
attached_to:
  - {to: evaluate-memory-over-time, as: technique}
---
To test memory writes, send the facts as chat messages, then reset the conversation history before asking the question, so only what the agent saved into memory can answer it.

## Sources
- sources/repos/letta-ai__letta-leaderboard.md: leaderboard/letta_bench/letta_bench_benchmark.py, a fresh agent per question (unmeasured)

## History
- 2026-11-18 b138: created from the letta-leaderboard repo study
