---
name: Select graders fail-closed against labelled dev items
kind: technique
attached_to:
  - {to: judge-grader-on-anchor-not-downstream, as: technique}
---
Select a grader by recall-weighted agreement with labelled dev items (a missed drawback costs 2x a false alarm); candidates with no dev opinion, or that pass, fail or abstain on everything, are dropped; the agent's score is never used.

## Sources
- notes/items/arxiv-org-abs-2610-11464.md: Eq 1 and App C; also weighs consensus on unlabelled train items and a size penalty

## History
- 2026-11-16 b56: created from the evolved-grader paper
