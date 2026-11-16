---
name: The spec-only phase found far more faults than the code-reading phase
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
The spec-only verifier phase found 27 fault-runs the code-reading mutation phase missed; the mutation phase alone found 7.

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: three small Python services near ceiling, one builder model

## History
- 2026-11-16 b27: created from the independent verifier study
