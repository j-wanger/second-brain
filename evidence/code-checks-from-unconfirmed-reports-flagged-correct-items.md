---
name: Code checks written from unconfirmed verifier reports flagged mostly correct items
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
Four code checks written from verifier-reported errors, judged on 20 sampled flags each, found 0, 2, 10 and 0 real errors. Three rested mostly on planted errors misread as production ones; the check for a real recurring error got 10.

## Sources
- sources/runs/check-content-rules.md: own run, preregistered; 20 flags per rule, one judging agent; one rule could not be scored as written on past lines, so its sample measures whether past statement changes lacked a cause

## History
- 2026-11-18 b167: created from own run check-content-rules
