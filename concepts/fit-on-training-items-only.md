---
name: Fit item parameters on training items only, never on the test items
aliases: [parameter leakage, oracle-only full fit]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
status: dropped
demoted_to: fit-on-training-items-only
---
When fitted item parameters, such as task difficulties, feed a held-out evaluation, fit them on training items only. A fit on all items leaks the test outcomes and serves only as an oracle bound.

## Implementations
- sources/repos/dariakryvosheieva__agent-psychometrics.md: the IRT model is refit on train tasks for each split; the all-tasks fit gives only the Oracle column

## History
- 2026-11-17 f-b121: created from the agent-psychometrics repo study (verifier b121, log 16911: no idea covered parameters fitted on test items leaking into held-out evaluation, so the outcome is new; the Sources line on two-stage-difficulty-prediction is removed, since the note does not show the two-stage fit)
- 2026-11-18 c: demoted to technique fit-on-training-items-only on holdout-matches-the-claim: "Fit them on training items only" because "a fit on all items leaks the test outcomes" is a way to keep the held-out set actually held out, as holdout-matches-the-claim requires ("score ... on held-out data").
