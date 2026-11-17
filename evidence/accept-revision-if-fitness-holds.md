---
name: Accept a model's revision only if a code-computed fitness does not drop
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Each turn the model proposes a revision; it replaces the current version only if a deterministic fitness (tests passed first, weighted static-analysis findings second) is not worse, and work continues from the best version, never the original.

## Sources
- notes/items/arxiv-org-abs-2508-14419.md: Algorithm 1; ties are accepted and the tests are visible, which invites overfitting

## History
- 2026-11-16 b50: created from the static-analysis feedback loop paper
