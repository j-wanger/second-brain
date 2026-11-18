---
name: Pass operators only a whitelisted projection of evaluation results
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Before evaluation results reach the operators that select and mutate candidates, keep only listed numeric metrics and the gate verdict; drop per-task vectors, free prose, verifier exceptions and the gate's private diagnostic text.

## Sources
- sources/repos/simple-agent-lab__RSIHub.md: src/evolve/public_feedback.py archive_row (unmeasured)

## History
- 2026-11-18 b155: created from the RSIHub repo study
