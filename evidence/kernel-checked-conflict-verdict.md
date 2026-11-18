---
name: A three-way conflict verdict backed by a kernel-checked proof
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Answer conflict, no-conflict or inconclusive as exit codes 1, 0 and 2. Back a conflict with a proof the Lean kernel re-checks using only standard axioms; if the proof fails, fall back to execution-only evidence, else inconclusive.

## Sources
- notes/items/arxiv-org-abs-2610-09159.md: SpecGuard run.py and checker.py

## History
- 2026-11-17 b75: created from SpecGuard
- 2026-11-18 b149: Sources line from the SpecGuard repo study
- 2026-11-18 f-b149: verifier b149 (log 19989): the paper note already cites SpecGuard run.py; the paper note of the same study (this repository is its artifact) already holds this on the item, so one study was cited twice; prmbiy__specguard line removed; statement unchanged
