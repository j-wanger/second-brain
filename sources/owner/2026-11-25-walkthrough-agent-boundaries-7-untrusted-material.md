---
type: owner
date: 2026-11-25
decision: agent-boundaries/7
channel: guided walkthrough in chat, led by the reviewer (Codex); relayed to the orchestrator by the reviewer
atlas_event: none (to be recorded with the other Agent boundaries decisions at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, agent-boundaries/7: how the system handles untrusted material

## The question put to the owner (as relayed by the reviewer, exactly)
Agent boundaries — decision 7 of 8: how should the system handle untrusted material?

I recommend keeping this principle, with clearer boundaries:
• When an agent can read private data, read attacker-controlled content and send data out, remove one of those capabilities or enforce the permitted data flow outside the model.
• Web pages, files, emails and tool results can supply task data. They cannot grant permission or redirect actions beyond the trusted request—even after being summarized or passed to another agent.
• Protect consequential writes and worker launches too. Removing network access alone does not prevent an injected instruction from deleting files or corrupting shared data.
• Check combinations of actions: a permitted read followed by a permitted send may still leak information. The check must cover the combined flow, including workers, rather than judging each call in isolation.

For example, an email may supply the text for a summary you requested; it cannot authorize sending your private notes to an address it names. Labels such as “untrusted” and injection detectors can help, but cannot be the enforcement boundary.

If those controls cannot support a broad workflow safely, narrow the workflow or its access. I would repair the check to test both malicious instructions and legitimate task data, with consistent grading.

Agree with these clarifications?

## The owner's answer, exactly
Agree with these clarifications

## Scope
Adoption in chat. Not yet recorded in the Atlas (theme closeout).
