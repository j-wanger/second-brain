---
name: A weak model's wrong code and wrong tests passed each other
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: independent-verifier, as: evidence+}
---
In a test-gated model cascade, when the smallest model scored under 10%, its wrong code and its own wrong tests passed each other, and the cascade's savings vanished.

## Sources
- notes/items/arxiv-org-abs-2405-15842.md: Sec. 5; the authors recommend dropping such models

## History
- 2026-11-17 b72: created from the code-model cascade paper
