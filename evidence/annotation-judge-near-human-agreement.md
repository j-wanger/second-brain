---
name: A failure-annotation judge reported 0.82 accuracy beside 0.78 human agreement
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: measure-labeller-agreement, as: evidence+}
---
A model judge labelling coding-agent failures reported 0.82 judge accuracy, beside 0.78 human agreement; the metric and sample sizes are not stated.

## Sources
- sources/repos/ND-SaNDwichLAB__coding-agent-misalignment.md: repo poster; sample sizes and metric not stated

## History
- 2026-11-17 f-b99: created (verifier b99, log 14415): the measured result moved off the audit-judge-against-humans Sources line
- 2026-11-17 f-fix-b103: name and statement give the two poster numbers side by side without comparing them (verifier fix-b103, log 15225): the metrics and sample sizes are unstated, so parity is not the source's claim
- 2026-11-19 f-b168: verifier b168 (log 22448): attached to measure-labeller-agreement as evidence+: human agreement (0.78) is reported beside the judge's accuracy
