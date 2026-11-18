---
name: Compare run monitors on length-matched runs
aliases: [episode AUC length inflation, episode-level AUC is not detection]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: judge-run-monitors-within-task, type: overlaps, why: "shared: a pooled monitor score can measure a confound instead of the monitor; differs: that one controls task difficulty, this one run length and the use of whole-run scores"}
status: dropped
demoted_to: length-match-before-ranking-monitors
---
A monitor's whole-run AUC, taken from its maximum score over a run, is an offline ranking, not a detection rate, and it rises with run length. Compare monitors on length-matched runs before calling one better.

## Implementations
- sources/repos/sunnydubey1111__agent-trajectory-sentinel.md: the README separates causal detection, steps saved and false-alarm rates, raised at a step, from episode AUC, which needs the whole run

## History
- 2026-11-18 b158: created from the agent-trajectory-sentinel repo study; judge-run-monitors-within-task controls task difficulty, not run length
- 2026-11-18 c: demoted to technique length-match-before-ranking-monitors on judge-run-monitors-within-task: 'Compare monitors on length-matched runs' is a second confound control in the choice decided by 'judged on runs of the same task, against a per-task base rate'.
