---
name: Keep only problems that few models solve
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Harden a benchmark by cross-model difficulty: have several models attempt every problem and keep only those solved by few of them; one benchmark kept 225 of 697 problems solved by 3 or fewer of 7 models.

## Sources
- sources/repos/Aider-AI__aider.md: 2024-12-21 polyglot post and problem_stats.py; unmeasured as a selection method

## History
- 2026-11-17 b87: created from the aider repo note
