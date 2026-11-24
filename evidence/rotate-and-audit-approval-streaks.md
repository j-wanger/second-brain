---
name: "Rotate reviewers and audit long approval streaks"
kind: technique
attached_to:
  - {to: review-only-the-anomalies, as: technique}
  - {to: shape-review-queue-for-reviewer-state, as: technique}
---
Support a human review gate by rotating reviewers, flagging long runs of approvals for a second look, and showing reviewers their approval trend next to defect data.

## Sources
- notes/items/arxiv-org-abs-2606-22721.md: the paper's recommendations; not tested

## History
- 2026-11-16 b42: created from the reviewer habituation study
- 2026-11-24 b187: also attached to shape-review-queue-for-reviewer-state (b187 promotion pass); kept on its earlier idea(s)
