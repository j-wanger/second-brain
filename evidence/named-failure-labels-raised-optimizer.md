---
name: Judge failure labels in reflection feedback raised optimizer scores
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
Adding a judge's labels from an automatically learned failure taxonomy to a prompt optimizer's evaluator feedback raised held-out scores by 2.3, 8.6 and 9.7 points on HotpotQA, IFBench and HoVer at the same $60 budget.

## Sources
- sources/repos/gepa-ai__gepa.md: named-failure-modes post; three paired seeds per arm with disjoint ranges; the taxonomy costs $4 to $6 outside the budget; the authors say its agreement values do not establish the judge's reliability on held-out data

## History
- 2026-11-17 b127: created from the GEPA repo study
