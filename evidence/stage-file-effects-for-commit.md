---
name: "One system stages an agent's file changes for the user to commit"
kind: technique
attached_to:
  - {to: show-checkable-evidence-not-explanations, as: technique}
---
Approval prompts can show commands rather than their file effects, so a routine-looking command can authorize hidden changes. One system stages an agent's file mutations until the user commits them; external sends cannot be staged this way.

## Sources
- sources/web/arxiv-2604-13536.md: YoloFS, from an analysis of 290 public reports and a system evaluation; no user study measured approval accuracy with effects shown against commands shown; the authors' own system, small task sets, filesystem actions only; one optional design, not a mandatory staging system

## History
- 2026-11-24 b189: created from the YoloFS paper, against show-checkable-evidence-not-explanations
- 2026-11-27 review-surface closeout: statement and display name revised per review-surface/1 (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; review/review-surface-1-idea-rewordings-2026-11-27.md); Sources line (sources/web/arxiv-2604-13536.md) revised per review-surface/1 (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; review/review-surface-1-metadata-2026-11-27.json); Atlas recording at the review-surface theme closeout.
