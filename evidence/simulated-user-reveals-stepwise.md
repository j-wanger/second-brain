---
merged_into: simulated-user-from-hidden-spec
name: A simulated user reveals its hidden task one step at a time
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Give a model playing the user the hidden task instruction; it reveals only what the current step needs, says it lacks any fact the instruction omits, and ends with a stop token once the goal is met.

## Sources
- sources/repos/sierra-research__tau-bench.md: tau_bench/envs/user.py; a verify variant regenerates a user turn up to 3 times until a model supervisor accepts it (unmeasured)

## History
- 2026-11-18 b155: created from the tau-bench repo study
- 2026-11-18 f-b155: verifier b155 (log 20682): merged into simulated-user-from-hidden-spec, which already holds a hidden-spec simulator that adds no facts, says it lacks them and stops when its intent is used up; rival node retired, Sources line moved
