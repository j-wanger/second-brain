---
type: owner
date: 2026-11-25
decision: agent-boundaries/2
channel: guided walkthrough in chat, led by the reviewer (Codex); relayed to the orchestrator by the reviewer
atlas_event: none (to be recorded with the other Agent boundaries decisions at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, agent-boundaries/2: secret handling

## Preceding explanation (the reviewer's, as the reviewer summarized it; not owner wording)
The default keeps secret values outside the agent, with a host-side tool supplying credentials only to allowed destinations. When substitution cannot support the task, the agent may handle the value only with an enforced boundary removing either its untrusted input or its ability to send data out. Redaction or instructions alone do not qualify, and if the boundary cannot be established the task needs another approach.

## The final question (as relayed by the reviewer, exactly)
Keep the narrow exception, or require secret values to remain outside the agent in every case?

## The owner's answer, exactly
Keep

## Reading (the reviewer's)
The owner chose to keep the default plus this narrow exception. Policy adoption in chat; not yet recorded in the Atlas.
