---
name: "Keep a model's test rewrite only if code checks pass"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Prompt a model with surviving mutants to strengthen tests, up to 3 passes of 10 survivors; keep a rewrite only if it parses and branch coverage does not drop, then remove added assertions that kill no extra mutant.

## Sources
- notes/items/gh-se2p-pynguin.md: Pynguin refinement/pipeline.py; code reading only, no agent-level evidence

## History
- 2026-11-16 b28: created, from Pynguin
