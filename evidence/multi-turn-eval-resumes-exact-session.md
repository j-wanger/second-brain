---
name: Multi-turn evals resume the exact session each turn
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Call the agent once per turn by resuming its exact session, never a latest-session lookup, check each turn's post-condition and carry captured values forward; an agent that cannot resume is an error, not one concatenated prompt.

## Sources
- sources/repos/alibaba__skill-up.md: evaluator/multiturn.go and the multi-turn design docs; a concatenated history cannot meet declared per-turn semantics

## History
- 2026-11-17 b112: created from the skill-up repo study
