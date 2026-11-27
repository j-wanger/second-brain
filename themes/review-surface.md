---
name: Review surface
status: proposed
---
How agent work is presented to the person overseeing it: what a person sees to make an informed review or approval, what a reviewer sees first and how they reach more detail, the order and size of a review queue, how a running agent reports its state, and how a review surface is tested (by reviewers' accuracy on planted errors). Reading not yet written.

## Strategy

Reading not yet written. Scope (FRAMEWORK §8d, owner decision 2026-11-24): the eighth theme, drawn from the agentic-UI and UX research waves (`review/lenses/expand/`). It holds how agent output reaches a human reviewer, not whether the work is right, which stays with verification. Until the reading is written, the theme's content is its decisions (`decisions/review-surface/`), listed above.

Settled so far ([decision: "What should a person see to make an informed review or approval?"], owner-approved 2026-11-27): show the person the decision to be made, the relevant work or proposed action and a usable basis for checking it, in proportion to the task, the reviewer and the consequences. Explanations may help understanding, while the maker's conclusions stay claims to check; evidence supports the particular claim and says what was checked, on which version and with what limits; important failures and gaps are visible with a practical route to the supporting detail, without copying every source onto one screen. An authorization binds what is shown and authorized to the operation executed through the trusted path. Existing valid authorization counts, and no new gate, staging system, fixed sample or per-item runtime test follows.

Also settled ([decision: "What should a reviewer see first, and how should they reach more detail?"], owner-approved 2026-11-27): organize the first view and the route to detail around the person's task and responsibility. A summary, a small artifact, a diff or a critical failure may start the view; simple views and useful layers are both allowed, with no fixed word limit, compulsory summary, full transcript or one-click rule. Keep relevant evidence, failures and omissions inspectable, keep access boundaries, and distinguish proposed from observed or applied work. Fit planning and implementation views to their needs, route suggested fixes to the people who must act on or assess them without hiding applied changes or necessary evidence, and treat an unaided human first pass as an option, not a rule. Confidence, preference or speed alone does not establish accuracy.

## Tensions and open questions

Reading not yet written. Open conflicts are listed on the decisions themselves. The other three review-surface decisions (queue order and size, running-state updates and testing the review surface) remain pending; this stub's one-line descriptions of them are not settled policy.

## Where our projects stand

Reading not yet written.

## History
- 2026-11-24: stub created with the v2 decision layer (theme added by owner decision, FRAMEWORK §8d); reading not yet written
- 2026-11-27: aligned with review-surface/1 only (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; owner answer "Yes"): summary scope phrase for the approved question, a settled-so-far paragraph in Strategy and a pending note in Tensions; the other four decisions remain pending; reading otherwise not yet written.
- 2026-11-27: aligned with review-surface/2 (sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md; owner answer "Yes"): summary scope phrase for the approved question, an also-settled paragraph in Strategy, and the Tensions pending note narrowed to the three remaining decisions; reading otherwise not yet written.
