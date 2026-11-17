---
name: Score a review agent by how people responded when the PR closed
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
When a pull request closes, gather the review agent's comments, human replies, reactions and final diff into one trace, and score engagement as the share of comments people replied to (up to 0.5) plus 0.3 if merged, max 0.8.

## Sources
- sources/repos/OpenHands__extensions.md: evaluate_review.py writes the trace for a later analysis signal; unmeasured

## History
- 2026-11-17 b101: created from the OpenHands extensions repo
