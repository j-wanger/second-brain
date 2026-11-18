---
name: "Rewrite one heuristic after each failure; stop on a success streak"
kind: technique
attached_to:
  - {to: practice-on-self-made-tasks, as: technique}
---
After each failed attempt an extractor rewrites one bullet-list heuristic from the failed trajectory and the solver retries with it; successes never change it. Stop at 3 consecutive successes or 8 failures.

## Sources
- notes/items/gh-illuin-tech-daedalus.md: DAEDALUS accumulate.py, paper Algorithm 3 (Ns = 3, Nf = 8)
- sources/repos/illuin-tech__daedalus.md: accumulate.py docstring and config.py (max_failures 8, num_success_to_continue 3)

## History
- 2026-11-16 b28: created, from DAEDALUS
- 2026-11-17 b132: Sources line added from the DAEDALUS repository note
