---
name: A three-way conflict verdict backed by a kernel-checked proof
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Answer conflict, no-conflict or inconclusive as exit codes 1, 0 and 2. Back a conflict with a proof the Lean kernel re-checks using only standard axioms; if the proof fails, fall back to execution-only evidence, else inconclusive.

## Sources
- notes/items/arxiv-org-abs-2610-09159.md: SpecGuard run.py and checker.py
- sources/repos/prmbiy__specguard.md: run.py starts every result as inconclusive, so an exception or exhausted budget leaves it there; provider exception text is not serialized since it can hold credentials

## History
- 2026-11-17 b75: created from SpecGuard
- 2026-11-18 b149: Sources line from the SpecGuard repo study
