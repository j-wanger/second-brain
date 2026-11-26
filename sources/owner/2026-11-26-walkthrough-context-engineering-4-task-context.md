---
type: owner
date: 2026-11-26
decision: context-engineering/4
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-context4-pending-question.md, unchanged from what was presented)
atlas_event: none (to be recorded with the other Context engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, context-engineering/4: what task context the agent receives, and what it establishes for itself

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
Context engineering — decision 4 of 9: what task context should the agent receive, and what should it establish for itself?

I recommend:

- Start from the relevant goal, agreed requirements, scope, constraints and completion criteria, using the existing spec or project records where sufficient. Planning may need broader context; execution should use an adequate spec and retrieve missing details when needed. The agent can gather this context within its authority; you do not have to prepare a new handoff form.
- Point to useful existing components, fixtures, examples, conventions and earlier verified work. Check that they fit the current task and version. Reuse suitable work; do not force reuse of something wrong, obsolete or unnecessarily complicated just because it already exists.
- Establish an honest baseline where changes could affect existing behavior. Use relevant checks or trustworthy results tied to the applicable version and environment. Say what passed, failed, was not run or remains uncertain; a narrow check is not an all-clear, and a failure is not “pre-existing” without evidence. This does not require the full test suite before every task or authorize unrelated repairs. Required checks still apply.
- Give useful locations when known, at the precision the task needs: a file, symbol, section, selector or exact span. Label suspected locations as leads and validate targets against the current material before acting. A pointer does not grant edit permission or prove that no other context matters; the agent may inspect relevant dependencies within its existing access. Keep the target-inspection rules already agreed.
- Deliver information that must not be missed before the relevant action. Inline material or accessible references can both work. Organize it so the agent can distinguish requirements, observed state, examples and hypotheses; use a readable format and preserve meaning, sources and uncertainty when shortening it. No fixed prompt layout, per-section budget or complete-history preload is required.
- Judge a recurring handoff or context-building method by completed work: missed requirements, wrong or unnecessary changes, quality, total cost and time. Checks should be proportionate. An ordinary useful pointer does not need a model-by-model experiment, and a test supplied with the known correct location does not establish that the system can find it in real work.

I would replace the draft's mandatory exact-line format, its experiment-before-location rule and its rigid baseline/reuse-list grading with these task-based checks. Missing evidence should remain explicit; demonstrated violations should fail even when another checklist item is present.

Agree with these refinements?

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only; the later Context engineering decisions remain pending. Not yet recorded in the Atlas (theme closeout).
