---
name: Store each agent run as a submission and score it in a separate pass
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Have the costly agent run write a submission file of findings, usage and trace, and score it in a separate cheap pass, so changing the judge rescores stored runs instead of re-running every model.

## Sources
- sources/repos/kodustech__kodus-ai.md: evals/scorer/README.md; one run pass costs far more than the judge

## History
- 2026-11-18 b136: created from the kodus-ai repo study
