---
name: Judge thinking helped at some decision points and hurt at others
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
Judge thinking at 4 decision points chosen on dev raised held-out scores from 54.7 to 57.9 (real) and 48.4 to 55.9 (constructed) but hurt 2 other points; those decisions cost about double and took 2.5 s, not 0.9.

## Sources
- sources/repos/qybaihe__mu.md: docs/nebius.md; one judge model, points chosen on dev and tested once on the held-out split; both gains hold at 95% by paired bootstrap

## History
- 2026-11-18 b151: created from the mu repo study
