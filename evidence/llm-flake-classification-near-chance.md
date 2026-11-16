---
name: Models could not tell flaky tests from test code alone
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: trivial-baseline-beside-skewed-scores, as: evidence+}
---
Classifying flaky tests from test code alone, LLMs reached best MCC 0.27 and 0.17 on two Java sets; on one, no prompt beat the all-flaky F1 of 0.92. Two humans rating 50 flaky tests agreed at kappa 0.57.

## Sources
- notes/items/arxiv-org-abs-2602-05465.md: three older models, Java only, no repository access; causes in helper side effects were invisible in the test code

## History
- 2026-11-16 b12: created from the LLM flaky-test classification study
- 2026-11-16 b33: Sources line added from the flaky-detection limits paper (a citation)
- 2026-11-16 f-b33: arxiv-org-abs-2607-09345 Sources line removed (verifier b33, log 4384): it cites the study already listed (arxiv-org-abs-2602-05465), so it double-counted one result
