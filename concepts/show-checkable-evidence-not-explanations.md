---
name: "Show a reviewer or approver a checkable basis, not only the agent's account"
aliases: ["informed review and approval", "checkable basis beside sign-off", "explanations can raise misplaced reliance"]
kind: principle
parent: null
theme: review-surface
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: approval-counts-as-oversight-only-when-tested, type: supports, why: "that one says when an approval counts as a check; this one says what a person reviewing or approving is shown so the basis can be checked, existing authorization still counting"}
  - {to: grade-by-world-evidence, type: overlaps, why: "shared: a verdict rests on checkable evidence, not the maker's account; differs: that one says what evidence grounds a verdict, this one what a person reviewing or approving is shown"}
---
Show a person reviewing or approving agent work the decision, the work or action and evidence for the particular claim. Explanations can aid understanding, but their conclusions stay claims to check; persuasive explanations or unchecked citations can mislead.

## Implementations
- sources/web/arxiv-2502-08554.md: the sources condition shows a person the material an answer rests on, which lowered reliance on incorrect answers where explanations did not (LLM question answering, crowd participants); policy note (review-surface/1): an explanation may sit beside the evidence to aid understanding, its conclusions staying claims to check

## Notes
- Most studies behind this are question answering, text classification and a maze task with mostly crowd participants; one small study (N=17) concerns AI code suggestions in an editor; none concerns agent pull requests or traces.
- In the maze studies, task difficulty, explanation difficulty and pay shifted whether explanations reduced overreliance; the authors read earlier null results as explanations not lowering the cost of verifying. This is not a universal rule that an explanation must prove itself.

## History
- 2026-11-24 b187: created in the b187 promotion pass from three independent web sources (Princeton CHI 2025, UW/MSR CHI 2021, Stanford CSCW 2023); closes holds log 23488, 23496 and 23495 (with their f-b186 corrections 23517, 23518: the sources prescription rests on arxiv-2502-08554 and the verification-cost condition of arxiv-2212-06823). Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
- 2026-11-24 f-b187: verifier b187 (log 23520): statement hedged to 'can raise', since arxiv-2212-06823 (now mixed) shows explanations cut overreliance when they lower the cost of verifying
- 2026-11-27 review-surface closeout: statement and display name revised per review-surface/1 (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; review/review-surface-1-idea-rewordings-2026-11-27.md); aliases revised per review-surface/1 (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; review/review-surface-1-metadata-2026-11-27.json); relation why (to approval-counts-as-oversight-only-when-tested) revised per review-surface/1 (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; review/review-surface-1-metadata-2026-11-27.json); relation why (to grade-by-world-evidence) revised per review-surface/1 (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; review/review-surface-1-metadata-2026-11-27.json); Implementations line (sources/web/arxiv-2502-08554.md) revised per review-surface/1 (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; review/review-surface-1-metadata-2026-11-27.json); Notes line (study scope) revised per review-surface/1 (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; review/review-surface-1-metadata-2026-11-27.json); Notes line (verification cost) revised per review-surface/1 (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; review/review-surface-1-metadata-2026-11-27.json); Atlas recording at the review-surface theme closeout.
