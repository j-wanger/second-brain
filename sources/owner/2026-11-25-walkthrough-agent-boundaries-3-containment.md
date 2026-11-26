---
type: owner
date: 2026-11-25
decision: agent-boundaries/3
channel: guided walkthrough in chat, led by the reviewer (Codex); relayed to the orchestrator by the reviewer
atlas_event: none (to be recorded with the other Agent boundaries decisions at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, agent-boundaries/3: containment during a run

## The final explanation and question (as relayed by the reviewer, exactly)
Agent boundaries 3/8: containment during a run. I recommend:
- Let the agent work freely within enforced file and network limits.
- Require stronger isolation for code an attacker could influence; an ordinary hardened container counts as partial protection.
- Check returned files for unsafe paths, symlinks and hooks; copying them out must not execute them.
- Preserve our agreed irreversible-action controls and existing authorization.
The tradeoff is setup and compatibility cost for stronger isolation. I also recommend fixing the check’s grading and distinguishing constrained tool connections from unrestricted host access.
Keep this policy and repair its check?

## The owner's answer, exactly
Yes

## Context (the reviewer's, not owner wording)
An earlier question in the same walkthrough named microVM or a separate user-space kernel as the stronger isolation and said the agent cannot widen the boundary. The reviewer reads the answer as: keep the policy and repair its check. Not yet recorded in the Atlas.
