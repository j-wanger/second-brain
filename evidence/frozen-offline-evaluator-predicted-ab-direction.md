---
name: For one multi-turn tool-using assistant, a frozen offline engagement evaluator matched later A/B results far better than its raw classifier score
kind: finding
attached_to:
  - {to: stage-harness-change-live, as: mixed}
---
For one multi-turn tool-using assistant, a frozen offline engagement evaluator reached 81.1% F1 on 113 contrasts from eight later A/B experiments with no wrong-direction calls, against 34.3% and 31 wrong-direction calls for the raw classifier score it is built on.

## Sources
- sources/web/arxiv-2609-25408.md: abstract only; one product, eight experiments after the freeze; engagement metrics, not task correctness; what kind of change each experiment made is not stated in the abstract

## History
- 2026-11-24 b189: created from the frozen offline evaluator preprint, against stage-harness-change-live
- 2026-11-24 f-b189: verifier b189 (log 23600): statement and Sources now say the 113 contrasts come from eight A/B experiments after the freeze, the source's sample; mixed unchanged
