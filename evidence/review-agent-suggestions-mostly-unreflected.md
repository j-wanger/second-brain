---
name: Most of a review agent's suggestions were not reflected in code
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
A model's analysis of 111 signals from a PR-review agent found about 28% of its suggestions reflected in the code, and about 60% of reviews with suggestions had none reflected. A model, not hand labelling, produced the frequencies.

## Sources
- sources/repos/OpenHands__extensions.md: analysis_results.md; approximate frequencies, no dates or reviewer model stated

## History
- 2026-11-17 b101: created from the OpenHands extensions repo
