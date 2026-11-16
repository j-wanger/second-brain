---
name: Score a run's tool calls with deterministic span checks
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Score agent runs from their span tree without a judge: tool-call correctness as a multiset, trajectory match by longest common subsequence over tool sequences, argument correctness, and a cap on tool calls.

## Sources
- notes/items/gh-pydantic-pydantic-ai.md: eval library in one framework, beside model judges; read, not run

## History
- 2026-11-16 b14: created from Pydantic AI
