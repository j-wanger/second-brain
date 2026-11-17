---
name: Hand the model facts code can compute, and mark the scan incomplete
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Compute anything with one right answer in code, such as whether a path is inside the project, and hand it to the model as a fact; the shell scanner marks itself incomplete on syntax it does not model.

## Sources
- sources/repos/FailproofAI__failproofai.md: facts.ts; the vendor's notes say the model cannot count, resolve paths or do arithmetic; unmeasured

## History
- 2026-11-17 b93: created from the failproofai repo study
