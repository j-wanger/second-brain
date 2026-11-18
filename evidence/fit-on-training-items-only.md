---
name: "Fit item parameters on training items only, never on the test items"
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
When fitted item parameters, such as task difficulties, feed a held-out evaluation, fit them on training items only. A fit on all items leaks the test outcomes and serves only as an oracle bound.

## Sources
- sources/repos/dariakryvosheieva__agent-psychometrics.md: the IRT model is refit on train tasks for each split; the all-tasks fit gives only the Oracle column

## History
- 2026-11-18 c: demoted from idea fit-on-training-items-only: "Fit them on training items only" because "a fit on all items leaks the test outcomes" is a way to keep the held-out set actually held out, as holdout-matches-the-claim requires ("score ... on held-out data").
