---
name: Score how an agent holds up when inputs change but meaning does not
aliases: [robustness ratio, perturbation robustness, structural robustness]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: small-gaps-need-intervals, type: overlaps, why: "shared: both vary task phrasing and other sources across runs; differs: that one varies them so an average converges, this one reports the drop under change as its own score"}
  - {to: report-repeat-success, type: supports, why: "both report a reliability measure beside mean accuracy"}
---
An accuracy measured on one fixed wording of tasks and tools does not show how the agent copes when they change but mean the same. Re-run under such changes and report accuracy as a ratio to the baseline.

## Implementations
- sources/repos/princeton-pli__hal-harness.md: HAL's reliability framework scores structural and prompt robustness as accuracy under perturbation divided by baseline accuracy, beside consistency, predictability and safety (unmeasured in the repo)

## History
- 2026-11-18 b149: created from the HAL harness repo study; no idea covered scoring an agent under meaning-preserving input changes
