---
name: Learned retrieval feedback gained on one corpus, not another
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Retrieval feedback learned from ratings improved NDCG@10 by +2.04 on one sealed corpus but -0.12 on another, whose interval includes 0, so it shipped off by default; the pass reading was chosen after the results.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval/decisions/p3-retrieval-feedback/VERDICTS.md; oracle ratings; recorded as a decision, not a preregistered outcome

## History
- 2026-11-17 b126: created from the gbrain repo study
