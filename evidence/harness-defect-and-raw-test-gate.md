---
name: A harness defect and a raw gate on model tests blocked correct programs
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A harness defect failed every parametrized test, causing 282 of 323 invalid tests, found after the runs. A raw gate on model-written tests blocked a correct program in 14 of 15 units, 8 after rescoring, 2 with valid tests only.

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: Table IV and scoring.py; the builder's program was correct in all 15 units
- sources/repos/besionisrael__assure-harness.md: study/PROTOCOL.md deviation log: the frozen runner called every test function without arguments, causing 282 of 323 invalid tests, found after the runs
- sources/repos/besionisrael__assure-harness.md: analysis/summary.md RQ4: raw verifier failures as a gate blocked 13 and 14 of 15 correct programs for two verifiers, 2 of 15 with false oracles removed; exploratory

## History
- 2026-11-16 b27: created from the independent verifier study
- 2026-11-17 f-b116: two Sources lines from the assure-harness repo, moved from the dropped duplicates runner-defect-faked-false-oracles and raw-verifier-gate-blocked-correct-programs (verifier b116); statement unchanged
