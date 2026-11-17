---
name: Rank memory systems by accuracy against context actually injected
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Rank memory-system candidates on a Pareto frontier of accuracy against context length, where each system reports the characters it actually injects per query, not the size of its stored state.

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: Meta-Harness text-classification benchmark.py and memory_system.py; a few-shot memory storing all examples reports only the N it injects; unmeasured

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
