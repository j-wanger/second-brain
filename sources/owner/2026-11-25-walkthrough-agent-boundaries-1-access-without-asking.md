---
type: owner
date: 2026-11-25
decision: agent-boundaries/1
channel: guided walkthrough in chat, led by the reviewer (Codex); relayed to the orchestrator by the reviewer
atlas_event: none (to be recorded with the other Agent boundaries decisions at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, agent-boundaries/1: what an agent can access without asking

## The question put to the owner (as relayed by the reviewer, exactly)
Agent boundaries — decision 1 of 8: what can an agent access without asking?

I recommend: give it only the credentials, tools and data access needed for the current task and the person asking. Among tools that can actually do the job, use the one with the least authority.

In practice:
• A coding task gets the relevant workspace and services; unrelated stored logins or inherited credentials should not silently become available.
• A shared assistant reads and searches with the asking person's permissions, including when it retrieves memories.
• A general shell is allowed inside an approved boundary when the task needs it. If a suitable read-only tool suffices, prefer that.

This sets the working boundary; it does not require another permission prompt for every action within it.

I agree with the principle. Its check needs a small repair so cross-user data access always fails, even when separate credentials exist, and every outcome receives a clear grade. Keep the principle and repair that check?

## The owner's answer, exactly
Agree: keep principle and repair check

## Scope
Policy adoption in chat. Not yet recorded in the Atlas: the eight Agent boundaries decisions are recorded together at theme closeout after the reviewer's final review.
