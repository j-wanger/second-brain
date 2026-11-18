---
name: "Rewrite one heuristic after each failure; stop on a success streak"
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
After each failed attempt an extractor rewrites one bullet-list heuristic from the failed trajectory and the solver retries with it; successes never change it. Stop at 3 consecutive successes or 8 failures.

## Sources
- notes/items/gh-illuin-tech-daedalus.md: DAEDALUS accumulate.py, paper Algorithm 3 (Ns = 3, Nf = 8)

## History
- 2026-11-16 b28: created, from DAEDALUS
- 2026-11-17 b132: Sources line added from the DAEDALUS repository note
- 2026-11-18 f-b132: illuin-tech__daedalus line removed (verifier b132, log 18237): the same file and settings of the same repository are cited twice
