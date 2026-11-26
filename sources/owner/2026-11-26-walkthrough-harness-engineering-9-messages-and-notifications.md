---
type: owner
date: 2026-11-26
decision: harness-engineering/9
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness9-pending-question.md, as displayed)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/9: when and how messages reach a working agent or a person

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 9 of 11: when and how should messages reach a working agent or a person?**

I recommend reliable delivery at a useful time, with urgency, authority and the recipient’s attention kept distinct.

In practice:

- Give incoming messages an accountable path: deliver them at a safe point, queue them for later, or redirect the current turn when appropriate. Do not silently drop or replace an accepted message. If delivery cannot be supported, report that; if its outcome is unknown, preserve that uncertainty and recover without blindly duplicating actions. Distinguish being queued or delivered from being understood, acted on or completed. Preserve the ordering that matters, handle duplicates and reconnects, and apply authorized edits, cancellations or superseding instructions without pretending earlier actions were undone.
- Choose timing by what the message changes. Routine peer updates can wait and arrive together; a correction that invalidates current work may need prompt delivery. Neither every peer message nor every new task must interrupt. Your agreed redirect mode remains: restart generation while preserving completed work and available displayed reasoning, with still-authorized terminal work continuing in the background and its outcome reported. Handle other running tools according to their actual cancellation guarantees. A stop or authority withdrawal takes precedence over ordinary continuation; enforce the agreed stop and budget controls outside the model, without waiting for it to read a message.
- Reconcile new input with the task before continuing. Additions, corrections, questions and cancellations can mean different things: preserve still-applicable goals, decisions and completed work, and change the affected plan. Answer a status question without silently abandoning the task. Surface a material ambiguity when no acceptable default exists. Recheck relevant live state before acting; receipt of a correction does not prove that the agent incorporated it. Keep the sender, intended recipient and conversation scope clear, with the agreed access and authorization rules. A peer message or quoted text cannot acquire the owner’s authority merely by entering their session.
- Keep unattended notifications quiet by default. Notify the person when their input is needed, the requested work finishes or fails, or a significant blocker, risk or agreed milestone warrants their attention. Useful progress in an active conversation and updates they requested remain allowed. Explain what happened, its consequence and any needed action. Avoid repeated alerts for the same event; after reconnection, reconcile current needs rather than replaying everything or suppressing an unresolved request that was never successfully surfaced. Existing applicable authorization still counts; silence is not approval.
- Report completion at the scope actually finished. A turn ending, an idle signal or one worker returning does not prove the task is complete. Account for relevant outstanding work and report partial, blocked, failed or stopped states accurately. An unrelated watcher or deliberately continuing service need not prevent completion forever; make remaining work and responsibility clear. Notification filters must not hide a required guard failure or replace its blocking and escalation rules.
- Send reminders to whoever can act next, using relevant activity, urgency and dependencies. Avoid nudging people who are already making progress or cannot unblock the work; repeated low-value activity should not hide a real stall. Use proportionate timing and escalation, rather than a universal delay or endless reminders. A focused question can help diagnose a stuck agent, alongside evidence, changed plans or other recovery. It is an option, not a required question template or a reason to disregard real limits.

I would replace the draft’s universal idle-only peer delivery, unconditional exactly-once delivery claim and blanket alert/reconnect rules with these requirements. The check should cover delivery races, duplicates, interruptions, changed goals, sender permissions, pending work and useful versus unnecessary notifications. No new messaging service is required.

**Agree with these refinements?**

## The owner's answer, exactly
Agreed

## Scope
Adoption in chat of this decision only; the later Harness engineering decisions remain pending. The earlier owner answer on the redirect mode (sources/owner/2026-11-25-answer-interrupt-mode-is-steer-answered-a78835795993.md) stays in force. Silence is not approval. Not yet recorded in the Atlas (theme closeout).
