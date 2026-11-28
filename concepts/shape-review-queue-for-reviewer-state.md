---
name: "Prioritize a review queue by consequences and capacity; treat reviewer-state signals as clues"
aliases: ["review queue priorities", "review capacity", "reviewer-state signals", "approval streaks"]
kind: principle
parent: null
theme: review-surface
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: vary-what-should-not-matter-to-a-judge, type: overlaps, why: "shared: a verdict moves with things unrelated to the case; differs: that one tests model judges, this one treats such drift in human reviewers as a clue when organizing a review queue"}
  - {to: review-only-the-anomalies, type: overlaps, why: "shared: a human review gate weakens under volume; differs: that one cuts how many patterned changes reach review, this one prioritizes, groups and sizes what does"}
---
Order and size a review queue by consequences, urgency, dependencies and available capacity, keeping related work together and deferred work visible. Reviewer-state signals such as long sessions or approval streaks are clues for a closer look, not proof of impairment.

## Implementations
- sources/web/nber-org-papers-w22026.md: asylum judges, loan officers and umpires decide cases in sequence, and the bias is strongest after streaks and for similar or close-in-time cases, conditions a queue's order affects (small per decision; queue reordering not tested); policy note (review-surface/3): such signals are clues for a closer look, not proof, and coherent batches stay allowed

## Notes
- Two field sources are outside software (clinicians; judges, loan officers, umpires); the agent-PR source shows drift across weeks of reviews, not within a session, and does not exclude agents improving.
- No source tested a reshaped queue; breaks, spacing, rotation or a second look are options where suitable, not rules inferred from where the drift was strongest.

## History
- 2026-11-24 b187: created in the b187 promotion pass from three independent sources (JAMA Intern Med, NBER w22026, the agent-PR reviewer habituation study); closes holds log 23501 and 23502; attaches reviewers-habituate-to-agent-prs and rotate-and-audit-approval-streaks, kept where they were. Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
- 2026-11-27 review-surface closeout: statement and display name revised per review-surface/3 (sources/owner/2026-11-27-walkthrough-review-surface-3-queue-priorities-and-capacity.md; review/review-surface-3-idea-rewordings-2026-11-27.md); aliases revised per review-surface/3 (sources/owner/2026-11-27-walkthrough-review-surface-3-queue-priorities-and-capacity.md; review/review-surface-3-metadata-2026-11-27.json); relation why (to vary-what-should-not-matter-to-a-judge) revised per review-surface/3 (sources/owner/2026-11-27-walkthrough-review-surface-3-queue-priorities-and-capacity.md; review/review-surface-3-metadata-2026-11-27.json); relation why (to review-only-the-anomalies) revised per review-surface/3 (sources/owner/2026-11-27-walkthrough-review-surface-3-queue-priorities-and-capacity.md; review/review-surface-3-metadata-2026-11-27.json); Implementations line (sources/web/nber-org-papers-w22026.md) revised per review-surface/3 (sources/owner/2026-11-27-walkthrough-review-surface-3-queue-priorities-and-capacity.md; review/review-surface-3-metadata-2026-11-27.json); Notes line (queue rules) revised per review-surface/3 (sources/owner/2026-11-27-walkthrough-review-surface-3-queue-priorities-and-capacity.md; review/review-surface-3-metadata-2026-11-27.json); Atlas recording at the review-surface theme closeout.
