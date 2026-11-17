---
name: Evolving only the harness around a frozen small model gained unevenly by benchmark
kind: finding
attached_to:
  - {to: scaffold-self-improvement-varies-by-task, as: evidence+}
---
Evolving only the harness around a frozen Qwen3-4B raised success from 16.51 to 95.41 on ALFWorld and 44.00 to 70.56 on DBBench, but reached 84.17 on Telecom, where another published harness reports 90.00.

## Sources
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: LEADERBOARD.md and README.md; artifacts from different methods and protocols, the bare row adapted from a paper, SD over test repeats of one checkpoint

## History
- 2026-11-17 b95: created from the dsh-harness-evolution repo study
