---
name: Accept a model's revision only if a code-computed fitness does not drop
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Each turn the model proposes a revision; it replaces the current version only if a deterministic fitness (tests passed first, weighted static-analysis findings second) is not worse, and work continues from the best version, never the original.

## Sources
- notes/items/arxiv-org-abs-2508-14419.md: Algorithm 1; ties are accepted and the tests are visible, which invites overfitting
- notes/items/arxiv-org-abs-2610-14808.md: Testuary keeps the best passing revision and merges it with the previous phase's suite, so scores cannot fall across phases

## History
- 2026-11-16 b50: created from the static-analysis feedback loop paper
- 2026-11-16 b56: Sources line from Testuary; statement unchanged
