---
name: "Judge difficulty from a cheap model's first turns, not the task text"
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
The task text may not show how hard a task is; the cheap model's first turns (files found, failing tests) can. Whether a learned router on them transfers across repositories is unsettled.

## Sources
- notes/items/arxiv-org-abs-2607-00053.md: SWE-Router runs the weak model K turns, then a value head on the partial trajectory decides continue or escalate
- notes/items/arxiv-org-abs-2607-00053.md: its more-information-never-hurts theorem holds for the ideal Bayes rule, not for a learned head, so it adds no practical guarantee
- notes/items/arxiv-org-abs-2607-00053.md: deterministic first-turn signals (module found, failed test runs, files touched) could stand in for a learned head (inferred, unmeasured)

## History
- 2026-11-18 c: demoted from idea route-on-early-turn-evidence: "Applied to choosing a cheap or strong model ... the cheap model's first turns ... can" show difficulty is a specific way to carry out match-compute-to-difficulty's "estimate difficulty and choose per task".
