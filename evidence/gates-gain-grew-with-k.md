---
name: Gates' gain grew as more trials had to pass
status: dropped
kind: finding
attached_to:
  - {to: report-repeat-success, as: evidence+}
---
Without gates, pass^k fell from 29.6% at k=1 to 8.0% at k=5; with the stronger gate set it fell from 46.0% to 32.0%, so mean success understated the gates' effect on consistency.

## Sources
- sources/repos/cvikasreddy__reason-less-verify-more-code.md: results/bootstrap_significance.md; 50 airline tasks, n=5 trials each, one budget model, unbiased pass^k estimator

## History
- 2026-11-17 b120: created from the Reason Less, Verify More code repo
- 2026-11-17 f-b120: dropped (verifier b120, log 16830: the widening pass^k gap from the same study is already in pre-write-gates-raised-success, now also attached to report-repeat-success)
