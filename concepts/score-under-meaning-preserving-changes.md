---
name: Score how an agent holds up when inputs change but meaning does not
aliases: ["perturbation robustness", "structural robustness"]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "small-gaps-need-intervals", type: "overlaps", why: "shared: both vary task phrasing and other sources across runs; differs: that one varies them so an average converges, this one reports how results change under verified meaning-preserving variation"}
  - {to: report-repeat-success, type: supports, why: "both report a reliability measure beside mean accuracy"}
---
An accuracy on one fixed wording of tasks and tools does not show how the agent copes when they change but mean the same. Check relevant variations, verifying each preserves the task; no fixed robustness formula is required.

## Implementations
- sources/repos/princeton-pli__hal-harness.md: HAL's reliability framework scores structural and prompt robustness as accuracy under perturbation divided by baseline accuracy, beside consistency, predictability and safety (unmeasured in the repo)

## History
- 2026-11-18 b149: created from the HAL harness repo study; no idea covered scoring an agent under meaning-preserving input changes
- 2026-11-27 evaluation closeout: statement revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); aliases revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); relation why (to small-gaps-need-intervals) revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
