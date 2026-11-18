---
name: Label a task gap by run outcomes over several trials
kind: technique
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: technique}
---
Run each underspecified variant several times and label it from outcomes: all trials fail is outcome-critical, all pass is benign, mixed is divergent; a judge only splits off runs that solve a different valid task.

## Sources
- notes/items/arxiv-org-abs-2602-10525.md: LHAW empirical classification of variants (Def. 3.1)
- sources/repos/scaleapi__lhaw.md: repo study, process_underspec_run.py; all-fail runs with one terminal state go to a model judge as possible new tasks; unmeasured

## History
- 2026-11-16 b62: created, from the LHAW paper; the gap's weight comes from observed runs, not a model's guess
- 2026-11-18 b154: Sources line from the LHAW repo study; statement unchanged
