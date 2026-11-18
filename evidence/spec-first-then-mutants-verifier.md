---
name: Verifier first writes guarantees from the spec, then reads the code
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Phase one sees only the spec and class name: list guarantees, open questions, and a guarantee per test. Phase two reads the code and targets surviving mutants.

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: study/assure/prompts.py, agents.py, mutation.py
- sources/repos/besionisrael__assure-harness.md: prompts.py and agents.py; phase two is shown a capped number of surviving mutants

## History
- 2026-11-16 b27: created from the independent verifier study
- 2026-11-17 b116: Sources line from the assure-harness repo note; statement unchanged
