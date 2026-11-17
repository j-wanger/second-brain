---
status: dropped
dropped_why: "verifier b82, log 12449: topic shares say nothing about whether review checks a change should exist, and the open-source split skews to maintainability"
name: A model reviewer wrote more bug comments and fewer readability comments than humans
kind: finding
attached_to:
  - {to: review-checks-correctness-not-need, as: evidence+}
---
On 300 internal pull requests, bugs made up 18.2% of a model reviewer's comments against 6.5% of human ones, and readability 33.2% against 46.0%.

## Sources
- notes/items/arxiv-org-abs-2510-05450.md: RQ1, Figs. 3-4; the taxonomy categories blur and have no inter-rater agreement

## History
- 2026-11-17 b82: created from the Atlassian review comment type study (arXiv 2510.05450)
- 2026-11-17 f-b82: dropped (verifier b82, log 12449: topic shares say nothing about whether review checks a change should exist, and the open-source split skews to maintainability)
