---
type: owner
date: 2026-11-25
decision: agent-boundaries/5
channel: guided walkthrough in chat, led by the reviewer (Codex); relayed to the orchestrator by the reviewer
atlas_event: none (to be recorded with the other Agent boundaries decisions at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, agent-boundaries/5: who controls the agent's limits

## The final explanation and question (as relayed by the reviewer, exactly)
Decision 5/8: who controls the agent’s limits? I recommend:

- Enforce budgets, stop switches, hard bans and permission limits outside the agent’s control.
- Let the agent propose changes; approval and application follow the separate authorized path.
- Prevent delegation or worker restarts from expanding authority or resetting the overall budget.
- Make stopping a run prevent further actions by its workers too.

The draft allows instructions alone to enforce some restraints after behavior tests pass. I’d restrict that exception to ordinary behavioral guidance. Passing tests must not replace protected controls with a promise in a prompt.

I’d also repair the check to test worker/restart bypasses and confirm allowed work still succeeds.

Keep this policy with those clarifications?

## The owner's answer, exactly
Yes

## Context (the reviewer's, not owner wording)
An earlier asynchronous question in the same walkthrough also said that stopping cannot undo an action already completed, and that the agent may propose the smallest permission or budget change it needs. Adoption in chat; not yet recorded in the Atlas.
