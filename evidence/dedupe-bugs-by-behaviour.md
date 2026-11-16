---
name: "Keep a planted bug only if it adds a unique wrong input-output pair"
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Count a program as buggy only if some input gives a wrong non-error output, and keep a mutant only if it adds a buggy input-output pair no kept mutant has, so near-duplicate bugs cannot inflate scores.

## Sources
- notes/items/gh-microsoft-intent-formalization.md: FSE'24 code_mutants/README.md

## History
- 2026-11-16 b28: created, from intent-formalization
