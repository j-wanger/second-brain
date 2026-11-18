---
name: Reviewers that ran their own tests still could not tell wrong from right
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence-}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Agent reviewers whose own test suites ran and exercised the code in 94-98% of reviews still discriminated only 4-19% of matched wrong and correct pairs; conditioning on such a suite moved no rate more than two points for nine reviewers.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: ten reviewers, 2,180 items each; budget 60 calls, 45 min tool time; the conditional reading excludes one reviewer whose undecided reviews drop out

## History
- 2026-11-17 b113: created from the BOBA-bench repository
