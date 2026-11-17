---
name: The optimizer sees aggregate scores and failure counts, never the eval
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Give an optimizer redacted probe questions, the aggregate score and the most frequent failure categories as counted strings. It never sees gold answers, verifier code, validation or test inputs, or the eval path; the evaluator runs outside it.

## Sources
- notes/items/gh-tencent-skillhone.md: SkillHone benchmark path (docs/benchmark-optimization.md, src/core/benchmark.ts); read, not run
- sources/repos/Tencent__SkillHone.md: the repo study: redacted probe questions only to infer reusable failure shapes, a ban on inspecting eval assets, and a pinned, fingerprinted eval commit

## History
- 2026-11-16 b24: created from SkillHone
- 2026-11-17 b106: Sources line from the SkillHone repo study; statement unchanged
