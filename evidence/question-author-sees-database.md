---
name: A question author with database access writes questions the agent answers from text files
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Have a generator agent with SQL access to the ground-truth database write questions needing references across about 4 files, each with exactly one answer, aiming at about 30% success; the tested agent sees the data only as text files.

## Sources
- sources/repos/letta-ai__letta-leaderboard.md: leaderboard/letta_file_bench/prompts, an evaluator accepts or rejects each question (unmeasured)

## History
- 2026-11-18 b138: created from the letta-leaderboard repo study
