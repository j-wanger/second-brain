---
name: Outcome predictors transferred worse to a new scaffold than a new model
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence-}
---
Predicting run outcomes for an unseen scaffold cost more than for an unseen model: success precision fell from 82.7% to 69.0%, so a stop monitor trained on other harnesses kills more runs wrongly.

## Sources
- notes/items/arxiv-org-abs-2609-02783.md: EarlyEval, TerminalBench no-same-scaffold split

## History
- 2026-11-17 b77: created from EarlyEval
