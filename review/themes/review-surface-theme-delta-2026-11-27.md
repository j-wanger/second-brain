# Review surface theme: framing changes of 2026-11-27

Source: sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md (owner answer "Yes" on review-surface/1), for the summary's scope phrase (what a person sees to make an informed review or approval, then what a reviewer sees first), the Strategy section's settled-so-far paragraph and the Tensions note that the other four review-surface decisions remain pending and the stub's one-line descriptions of them are not settled policy. sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md (owner answer "Yes" on review-surface/2), for the summary's scope phrase (what a reviewer sees first and how they reach more detail), the Strategy section's also-settled paragraph and the Tensions note narrowed to the three remaining pending decisions. sources/owner/2026-11-27-walkthrough-review-surface-3-queue-priorities-and-capacity.md (owner answer "Yes" on review-surface/3), for the summary's scope phrase (how a review queue is prioritized and kept manageable), the Strategy section's second also-settled paragraph and the Tensions note narrowed to the two remaining pending decisions. sources/owner/2026-11-27-walkthrough-review-surface-4-progress-and-completion.md (owner answer "Yes" on review-surface/4), for the summary's scope phrase (how an agent keeps a person informed while work is running), the Strategy section's third also-settled paragraph and the Tensions note narrowed to the one remaining pending decision. sources/owner/2026-11-27-walkthrough-review-surface-5-evaluating-the-review-surface.md (owner answer "Agreed" on review-surface/5), for the summary's scope phrase (how we know a review surface helps people do the work, replacing the planted-errors-only framing), the Strategy section's fourth also-settled paragraph and the Tensions note now saying all five decisions are agreed. A closeout synthesis of the five agreed decisions then replaces the placeholders: the summary becomes a synthesis (replacing the scope phrases above), the Strategy scope paragraph states the combined approach, Tensions lists the tensions the decisions balance and the thin evidence, and Where our projects stand says no project was assessed and runtime or oversight effectiveness is unmeasured; no new policy. Pull bookkeeping after the closeout: the pull ec0a1181 set status agreed and appended its History line (theme signed off in the Atlas); no wording change. Compared with themes/review-surface.md at 742684e9; the delta is cumulative for this theme's walkthrough (every Before is nonempty and occurs exactly once in the baseline; applying the blocks in order reconstructs the current file exactly).

## Changes (6 blocks)
- Before:

      status: proposed

  After:

      status: agreed

- Before:

      How agent work is presented to the person overseeing it: what a sign-off item shows first, approval prompts, the order and size of a review queue, how a running agent reports its state, and how a review surface is tested (by reviewers' accuracy on planted errors). Reading not yet written.

  After:

      How agent work is presented to the person overseeing it. Show the decision and a checkable basis, fitted to the person's task and role; prioritize review by consequences and capacity, never approving deferred work by default; keep running work truthfully visible; and judge a surface by whether it helps that work, with usability counting while required quality and authority hold. Review efficiency never changes authority.

- Before:

      Reading not yet written. Scope (FRAMEWORK §8d, owner decision 2026-11-24): the eighth theme, drawn from the agentic-UI and UX research waves (`review/lenses/expand/`). It holds how agent output reaches a human reviewer, not whether the work is right, which stays with verification. Until the reading is written, the theme's content is its decisions (`decisions/review-surface/`), listed above.

  After:

      Scope (FRAMEWORK §8d, owner decision 2026-11-24): the eighth theme, drawn from the agentic-UI and UX research waves (`review/lenses/expand/`). It holds how agent output reaches a human reviewer, not whether the work is right, which stays with verification. Its five decisions, all owner-agreed in chat on 2026-11-27, form one approach: a person reviewing, approving or following agent work gets the decision and a basis they can check, presented for their task and role, in a queue that gives consequential decisions attention without changing anyone's authority, with honest status while work runs; and a surface is judged by whether it helps that work, not by confidence or liking alone. Each paragraph below states one decision; the decisions (`decisions/review-surface/`) govern.

      Settled so far ([decision: "What should a person see to make an informed review or approval?"], owner-approved 2026-11-27): show the person the decision to be made, the relevant work or proposed action and a usable basis for checking it, in proportion to the task, the reviewer and the consequences. Explanations may help understanding, while the maker's conclusions stay claims to check; evidence supports the particular claim and says what was checked, on which version and with what limits; important failures and gaps are visible with a practical route to the supporting detail, without copying every source onto one screen. An authorization binds what is shown and authorized to the operation executed through the trusted path. Existing valid authorization counts, and no new gate, staging system, fixed sample or per-item runtime test follows.

      Also settled ([decision: "What should a reviewer see first, and how should they reach more detail?"], owner-approved 2026-11-27): organize the first view and the route to detail around the person's task and responsibility. A summary, a small artifact, a diff or a critical failure may start the view; simple views and useful layers are both allowed, with no fixed word limit, compulsory summary, full transcript or one-click rule. Keep relevant evidence, failures and omissions inspectable, keep access boundaries, and distinguish proposed from observed or applied work. Fit planning and implementation views to their needs, route suggested fixes to the people who must act on or assess them without hiding applied changes or necessary evidence, and treat an unaided human first pass as an option, not a rule. Confidence, preference or speed alone does not establish accuracy.

      Also settled ([decision: "How should a review queue be prioritized and kept manageable?"], owner-approved 2026-11-27): order review by the consequences of a mistake or delay, urgency, dependencies and benefit, keeping deferred work discoverable and reconsidered; group related work without hiding distinct decisions, dependencies, the combined effect or required checks; fit the workload to the review needed and the capacity available, deferred, unread or timed-out work never becoming approved by default. Reviewer-state signals such as long sessions or approval streaks are clues, not proof, and breaks, rotation, spacing or second looks are options. Judge changes by mistakes caught and missed, wrongful rejections, delay, rework and effort with proportionate evidence; no compulsory logs, monitoring, session limit or experiment, and observation stays within access, privacy, consent and retention rules. Review efficiency never changes authority, and extra review volume never automatically lowers controls.

      Also settled ([decision: "How should an agent keep a person informed while work is running?"], owner-approved 2026-11-27): show enough truthful, timely information for the person to understand the work, intervene and know the outcome without watching every step. Represent actual state and freshness from suitable observations, update when it helps with reasonably based estimates, show intermediate work where useful with plans, actions and checked outcomes kept distinct, make needed input and the existing ways to steer, pause or stop clear (silence is not approval, and a stop request is not a confirmed stop), and report actual completion and reconcile state on reconnection under the agreed message-delivery rules. No universal states, full transcript, constant monitoring or fixed cadence follows; trust or satisfaction alone does not establish correctness or oversight.

      Also settled ([decision: "How do we know a review surface helps people do the work?"], owner-agreed 2026-11-27): judge a surface by the person's intended task, role and benefit, with required quality, access and authorization boundaries holding. When review quality is claimed, assess people and surface together on credible acceptable and defective work with independently justified expectations, counting both missed or accepted defects and wrongly rejected correct work; planted faults are one optional method. Check the surface's own behaviour (right work, version, evidence, status, permissions and action binding), compare useful outcomes and full effort fairly, and let usability and effort benefits justify shipping while mandatory requirements hold; speed, confidence or satisfaction alone does not show better oversight. Reuse applicable evidence and reassess what a change could affect, with no full study after every edit, fixed design or new monitoring.

- Before:

      Reading not yet written. Open conflicts are listed on the decisions themselves.

  After:

      All five review-surface decisions are owner-agreed in chat; the earlier conflict notes on them are marked historical, and the decisions govern. The tensions they balance:

      - Usability against review quality: clearer, faster or better-liked surfaces are legitimate benefits, but they can raise confidence without raising accuracy; experience benefits justify shipping only while required quality and authority hold.
      - Explanations and summaries against independent checking: they help understanding and navigation, while the maker's conclusions stay claims, and persuasive text or unchecked citations can raise misplaced reliance.
      - Capacity against controls: reducing review load is encouraged, but deferred, unread or timed-out work is never approved by default, and review volume never lowers controls.
      - Visibility against attention: updates help when they inform a decision; fixed states, constant narration and monitoring are not required.
      - Thin evidence: the filed studies are small, crowd-based or outside agent review (question answering, mazes, clinics, courts, an in-car assistant), several report perceived outcomes or non-detection. These findings do not establish that Second Brain's review surface improves oversight in actual project use.

- Before:

      ## Where our projects stand

      Reading not yet written.

  After:

      ## Where our projects stand

      Not assessed. This walkthrough settled policy only: no project's review views, approval prompts, queues or progress displays have been checked against these decisions here, and their effect on runtime behaviour or oversight is unmeasured.

- Before:

      - 2026-11-24: stub created with the v2 decision layer (theme added by owner decision, FRAMEWORK §8d); reading not yet written

  After:

      - 2026-11-24: stub created with the v2 decision layer (theme added by owner decision, FRAMEWORK §8d); reading not yet written
      - 2026-11-27: aligned with review-surface/1 only (sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md; owner answer "Yes"): summary scope phrase for the approved question, a settled-so-far paragraph in Strategy and a pending note in Tensions; the other four decisions remain pending; reading otherwise not yet written.
      - 2026-11-27: aligned with review-surface/2 (sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md; owner answer "Yes"): summary scope phrase for the approved question, an also-settled paragraph in Strategy, and the Tensions pending note narrowed to the three remaining decisions; reading otherwise not yet written.
      - 2026-11-27: aligned with review-surface/3 (sources/owner/2026-11-27-walkthrough-review-surface-3-queue-priorities-and-capacity.md; owner answer "Yes"): summary scope phrase for the approved question, an also-settled paragraph in Strategy, and the Tensions pending note narrowed to the two remaining decisions; reading otherwise not yet written.
      - 2026-11-27: aligned with review-surface/4 (sources/owner/2026-11-27-walkthrough-review-surface-4-progress-and-completion.md; owner answer "Yes"): summary scope phrase for the approved question, a third also-settled paragraph in Strategy, and the Tensions pending note narrowed to the one remaining decision; reading otherwise not yet written.
      - 2026-11-27: aligned with review-surface/5 (sources/owner/2026-11-27-walkthrough-review-surface-5-evaluating-the-review-surface.md; owner answer "Agreed"): summary scope phrase for the approved question, replacing the earlier planted-errors-only framing; a fourth also-settled paragraph in Strategy; the Tensions pending note replaced, all five decisions now agreed; reading otherwise not yet written.
      - 2026-11-27: closeout synthesis of the five agreed decisions (owner walkthrough sources for review-surface/1 to /5): summary rewritten as a synthesis, Strategy scope paragraph states the combined approach, Tensions lists the tensions the decisions balance and the thin evidence, and Where our projects stand says no project was assessed and runtime or oversight effectiveness is unmeasured; no new policy.
      - 2026-11-27 p: signed off in the Atlas
