---
name: Updating memory was the weakest memory skill on one leaderboard
kind: finding
attached_to:
  - {to: evaluate-memory-over-time, as: evidence+}
---
On one memory leaderboard, a small model scored 94.33 on archival memory reads but 0.0 on core memory updates; the top model reached 100.0 on hard writes but 72.33 on updates.

## Sources
- sources/repos/letta-ai__letta-leaderboard.md: data/letta_memory_leaderboard.yaml (openai-gpt-4.1-nano, claude-4-sonnet-extended); no limits stated, penalty use unstated, repo archived

## History
- 2026-11-18 b138: created from the letta-leaderboard repo study; a read-only test would have missed the failed update
