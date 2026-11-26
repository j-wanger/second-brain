---
type: owner
date: 2026-11-25
decision: agent-boundaries/6
channel: guided walkthrough in chat, led by the reviewer (Codex); relayed to the orchestrator by the reviewer
atlas_event: none (to be recorded with the other Agent boundaries decisions at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, agent-boundaries/6: what happens when a guard cannot verify an action

## The question put to the owner (as relayed by the reviewer, exactly)
Agent boundaries — decision 6 of 8: what happens when a guard cannot verify an action?

I recommend:
• A required safety guard blocks the affected action if its input is missing, malformed or unreadable, or if the guard crashes, times out or is unavailable. Valid empty data should still be accepted when the guard's input rules allow it.
• A model may recommend additional caution, but cannot override a safety guard's denial. Text claiming approval does not create authority.
• Repeated guard failures trigger a bounded retry, then a clear pause and escalation—not an endless loop or an automatic bypass. Safe diagnostic work can continue within its existing permissions.
• Clearly advisory quality checks may remain nonblocking, but their failure must be reported accurately.

The draft currently allows a model to clear code denials if measurements suggest fewer false alarms are worth the added risk. I recommend removing that exception for protected controls. If a guard is wrong, repair it through the separate authorized path, then recheck the action.

I would also repair the check to test real failure cases, valid inputs and the missing-guard path, with consistent grading.

Agree with this policy and those refinements?

## The owner's answer, exactly
Agree with these refinements

## Scope
Adoption in chat. Not yet recorded in the Atlas (theme closeout).
