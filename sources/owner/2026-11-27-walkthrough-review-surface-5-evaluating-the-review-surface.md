---
type: owner
date: 2026-11-27
decision: review-surface/5
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (567 words; SHA-256 0fce56ed9aa06edd85f880ce95da54624a14d6d1584a11a2729cfaa35bd67679)
atlas_event: none (to be recorded with the Review surface decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, review-surface/5: evaluating review quality, usability and effort

## The question put to the owner (asked inline, exactly)
**Review surface — decision 5 of 5: how do we know a review surface helps people do the work?**

I recommend judging the surface against what the person needs to accomplish: understanding the work, making sound decisions, finding important problems and acting with appropriate effort. Better usability is valuable; greater confidence alone does not prove better judgment.

- **Start with the intended use and claim.** Identify the task, the person's role and the benefit sought, using existing requirements where adequate. Planning, checking a specification, approving an action and following progress need different evidence. A clearer status message or easier navigation can justify a usability improvement without claiming that reviewers catch more defects. Required quality, access and authorization boundaries still have to hold.

- **Check the person and surface together when assessing review quality.** Use relevant acceptable work and defects, including important exceptions and legitimate alternatives. Establish expected judgments from requirements and credible evidence independently of the verdict being assessed; keep ambiguity and disputed labels visible. Check mistakes missed or accepted and correct work wrongly rejected, with consequential errors visible rather than hidden in one overall score. Appropriate clarification, deferral or refusal can be correct. Known past cases, controlled scenarios or planted faults can help, but planted errors and a new benchmark are not mandatory, and a few successful catches do not establish complete coverage.

- **Check that the surface itself behaves correctly.** Where relevant, verify that it shows the right work, version, evidence and current status; makes needed detail and uncertainty accessible; respects permissions; and connects the person's response to the intended action and target. Exercise consequential failures such as missing evidence, stale displays, interrupted work or failed actions. A convincing display cannot substitute for a functioning authorization or stop control. Existing tests, inspection and records may provide adequate evidence; an automated UI check alone does not establish how well people understand or review the work.

- **Compare useful outcomes and the full effort.** Use a relevant existing or simpler view as a comparison where it helps. Keep important differences in tasks, people, experience, models and conditions comparable, account for them or limit the conclusion. Consider decision quality, useful interventions, time, rework, learning, accessibility, frustration and maintenance where they matter. Preferences and perceived effort are legitimate experience evidence; distinguish them from measured time and accuracy. Speed or satisfaction can be a reason to ship when relevant requirements remain satisfied. They cannot compensate for a required check failing or prove that oversight improved.

- **Keep conclusions and rechecking proportionate.** State what the cases, users and conditions actually support, with relevant uncertainty and missing results. Offline tests and observations in real use answer different questions and can complement each other; a prototype does not by itself establish deployed benefit. Reuse applicable evidence and check what a change could affect, rather than requiring a new full human study after every edit. Reassess review reliability when relevant changes could invalidate it. No fixed sample, experiment design, continuous monitoring or new logging system is required, and observation stays within the agreed access, privacy, consent and retention rules.

I would replace the draft's accuracy-only shipping rule and automatic rescoring after every surface change with these checks for the intended benefit, reviewer errors, functional correctness, effort and justified claims. The already-agreed independent acceptance and protected-control requirements remain. This approves the policy, not a particular experiment, deployment or change to permissions.

**Agree with these refinements?**

## The owner's answer, exactly
Agreed

## Scope
Adoption in chat of Review surface decision 5 with the displayed refinements. Judge the surface by the person's intended task, role and benefit, with required quality, access and authorization boundaries preserved. When assessing review quality, assess people and the surface together on credible acceptable and defective work, using independently justified expectations, important exceptions, legitimate alternatives and visible uncertainty. Count missed or accepted defects and wrongly rejected correct work; appropriate clarification, deferral or refusal can be correct. Check relevant functional behavior, evidence, versions, state, permissions and action/target binding; a display does not replace an authorization or stop control. Compare relevant outcomes and full effort fairly, with experience benefits allowed as reasons to ship while mandatory requirements hold; speed, confidence and satisfaction alone do not prove better oversight. Match evidence, scope and uncertainty to claims, combining offline and real-use evidence where appropriate; reuse applicable evidence and reassess relevant changes without a new full human study after every edit. No universal sample, design, planted-fault benchmark, continuous monitoring or new logging system. Existing acceptance and protected controls remain. All five Review surface decisions are now agreed in chat. Policy/checker consistency work and the already-authorized theme closeout may proceed; this answer is not direct agreement to every bundled idea or authorization for a particular experiment, deployment, new monitoring, spending or permission change.
