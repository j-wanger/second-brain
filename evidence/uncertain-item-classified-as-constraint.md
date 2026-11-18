---
name: "A classifier cascade treats an uncertain item as a constraint"
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
  - {to: type-memory-by-distortion-tolerance, as: technique}
---
Classify memory items by cascade: regex accepted at confidence 0.85 or above, then embedding prototypes at 0.55 or above, then a model adjudicator; an item scoring below 0.40 on the encoder is treated as a constraint, so doubt fails safe.

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: knowledge_triage/classifier_cascade.py; unmeasured as a fail-safe
- sources/repos/searchsim-org__knowledge-triage-skill.md: references/classifier.md documents the cascade ending in abstain-as-constraint, with source-authority weights; not implemented in triage.py

## History
- 2026-11-18 b154: created from the knowledge-triage repo study
- 2026-11-18 b154: also attached to type-memory-by-distortion-tolerance as technique
- 2026-11-18 b154: Sources line from the knowledge-triage skill repo study; statement unchanged
