---
name: Evolving only the harness around a frozen small model gained heavily on every agent benchmark
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Evolving only the harness around a frozen Qwen3-4B raised success on every agent benchmark: ALFWorld 16.51 to 95.41, DBBench 44.00 to 70.56, Telecom 25.83 to 84.17, where another published harness reports 90.00.

## Sources
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: LEADERBOARD.md and README.md; artifacts from different methods and protocols, the bare row adapted from a paper, SD over test repeats of one checkpoint

## History
- 2026-11-17 b95: created from the dsh-harness-evolution repo study
- 2026-11-17 f-b95: verifier b95 (log 13956): restated with Telecom's bare 25.83 (all agent benchmarks gained heavily, not unevenly); detached from scaffold-self-improvement-varies-by-task, which it does not support; attached to record-harness-version (a large change with the model unchanged)
