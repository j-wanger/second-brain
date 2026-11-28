---
name: "Reviewers of agent pull requests approved more and commented less over time"
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
  - {to: review-only-the-anomalies, as: evidence+}
  - {to: shape-review-queue-for-reviewer-state, as: evidence+}
---
Per reviewer, approval of agent pull requests rose from 30.1% to 36.8% early versus late (27.9% to 42.4% across deciles); change requests fell from 11.2% to 5.6%, comments per review 22% and words 28%.

## Sources
- notes/items/arxiv-org-abs-2606-22721.md: 400 reviewers with 10 or more agent reviews; no defect or revert measure, so agents improving is not excluded; paired effect modest (d = 0.25); the decile figures pool reviewers by experience and are not a clean within-reviewer estimate; no within-session fatigue measure
- notes/items/arxiv-org-abs-2606-22721.md: experience, not calendar date, carried the rise (+0.11 against -0.007); PR size flat; approval of human PRs in the same repos fell
- notes/items/arxiv-org-abs-2606-22721.md: approval change and comment change correlated at rho = -0.556; 52% of reviewers grew more approving, 28% less

## History
- 2026-11-16 b42: created from the reviewer habituation study
- 2026-11-16 b42: controls from the same source added
- 2026-11-16 b42: per-reviewer correlation from the same source added
- 2026-11-24 b187: also attached to shape-review-queue-for-reviewer-state (b187 promotion pass); kept on its earlier idea(s)
- 2026-11-27 review-surface closeout: Sources line (notes/items/arxiv-org-abs-2606-22721.md; first) revised per review-surface/3 (sources/owner/2026-11-27-walkthrough-review-surface-3-queue-priorities-and-capacity.md; review/review-surface-3-metadata-2026-11-27.json); Atlas recording at the review-surface theme closeout.
