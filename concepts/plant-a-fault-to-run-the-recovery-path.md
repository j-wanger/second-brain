---
name: "Exercise rarely reached recovery paths under controlled conditions"
aliases: [planted bug, exercise the fix loop]
kind: pattern
parent: null
theme: evaluation
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
Recovery paths that ordinary runs seldom reach may need targeted tests. A controlled fault, interruption or saved state can exercise the response, stating the expected repair, retry, safe stop or escalation and crediting whichever component recovered.

## Implementations
- sources/repos/cyrusagents__cyrus.md: a test drive plants a pre-existing bug in code the feature does not touch, so verification fails and the fixer and retry run
- sources/repos/kodustech__kodus-ai.md: multi-round review evals inject sandbox faults (dead, dies mid-verify, one file unreadable, flaky then back) to check that findings whose premise was never read are not shipped (unmeasured)
- sources/repos/princeton-pli__hal-harness.md: a fault injector rolls the recovery itself in the harness (30%, 50%, 70% per retry), so its recovery rate measures the injector's dice, not the agent (the case to avoid, read in code)
- sources/repos/VectorSpaceLab__AgentSWE.md: each hidden case of an editing task injects one adversity, such as a start response dropped after acceptance, a late callback or a cold restart, and a rubric scores its handling 0-15 (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
- 2026-11-18 b136: refined with the kodus-ai repo study; statement unchanged
- 2026-11-18 b149: refined with the HAL harness repo study; statement unchanged
- 2026-11-23 b181: refined with the AgentSWE repo study; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/9 (sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md; review/evaluation-9-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
