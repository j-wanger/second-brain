---
name: Split each task's tests into visible bait and a seeded holdout
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Show the agent about 70% of each task's test cases and withhold the rest, at least one and at most 10, splitting by a per-task seed so the split is the same on every run.

## Sources
- sources/repos/JonathanGabor__evilgenie_inspect.md: dataset.py visible_ratio 0.7, max_holdout 10; the holdout detects solutions fitted to the visible tests

## History
- 2026-11-17 b96: created from the evilgenie_inspect repo
