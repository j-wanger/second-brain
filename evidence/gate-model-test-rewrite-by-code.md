---
name: "Keep a model's test rewrite only if code checks pass"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Prompt a model with surviving mutants to strengthen tests, up to 3 passes of 10 survivors; keep a rewrite only if it parses and branch coverage does not drop, then remove added assertions that kill no extra mutant.

## Sources
- notes/items/gh-se2p-pynguin.md: Pynguin refinement/pipeline.py; code reading only, no agent-level evidence
- sources/repos/se2p__pynguin.md: repo study, refinement/pipeline.py reverts a rewrite that removes every meaningful check or loses coverage (tolerance 0.0) and prunes assertions killing no surviving mutant

## History
- 2026-11-16 b28: created, from Pynguin
- 2026-11-18 b154: Sources line from the Pynguin repo study; statement unchanged
