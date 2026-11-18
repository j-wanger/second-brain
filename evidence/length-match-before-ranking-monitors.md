---
name: "Compare run monitors on length-matched runs"
kind: technique
attached_to:
  - {to: judge-run-monitors-within-task, as: technique}
---
A monitor's whole-run AUC, taken from its maximum score over a run, is an offline ranking, not a detection rate, and it rises with run length. Compare monitors on length-matched runs before calling one better.

## Sources
- sources/repos/sunnydubey1111__agent-trajectory-sentinel.md: the README separates causal detection, steps saved and false-alarm rates, raised at a step, from episode AUC, which needs the whole run

## History
- 2026-11-18 c: demoted from idea length-match-before-ranking-monitors: 'Compare monitors on length-matched runs' is a second confound control in the choice decided by 'judged on runs of the same task, against a per-task base rate'.
