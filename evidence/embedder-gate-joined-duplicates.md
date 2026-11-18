---
name: A dedup merge guard joined far more duplicates with an embedder
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A model dedup of review comments behind an embedding merge guard joined 47 of 48 gold duplicate pairs; without the embedder, the guard fell back to a lexical veto and joined 10 of 48.

## Sources
- sources/repos/kodustech__kodus-ai.md: evals/dedup-groups; first 2 PRs of the controlled set only, no repeat count

## History
- 2026-11-18 b136: created from the kodus-ai repo study
