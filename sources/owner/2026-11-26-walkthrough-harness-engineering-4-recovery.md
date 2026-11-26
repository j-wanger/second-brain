---
type: owner
date: 2026-11-26
decision: harness-engineering/4
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness4-pending-question.md, as displayed)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/4: how long-running or interrupted work preserves progress and recovers safely

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 4 of 11: how should long-running or interrupted work preserve progress and recover safely?**

I recommend making useful progress recoverable, then choosing recovery by what actually happened and what remains valid.

In practice:

- Keep the continuation state the product needs in durable records within the agreed access and retention boundaries: relevant artifacts, decisions, accepted and unfinished work, outstanding actions and the evidence needed to resume. Existing project files and records can suffice; no separate tracker or full transcript copy is required for every task. Make the recovery point and any unsaved or uncertain work clear rather than promising that every interruption loses nothing.
- Choose continuation, resume, reset or restart to fit the failure, available state and cost. Preserve useful work where it remains valid; neither “always continue” nor “always start fresh” is a universal rule. Use the task-dependent work units we just agreed, respecting actual dependencies rather than one fixed order for building components. A context limit does not automatically require one new session per unit.
- Distinguish attempted, completed, checked and accepted work. Acceptance must follow the applicable checks and authority, not just a changed status flag. Save useful checkpoints and avoid needlessly redoing accepted work, but recheck or reopen affected results when requirements, dependencies, inputs or the environment change. Preserve required independent acceptance and relevant integration checks; not every task needs code tests or a merge before its session can end.
- Diagnose from the available evidence and recheck the current target before retrying. Keep an unknown cause labelled unknown. A bounded diagnostic retry can be reasonable when it is safe and informative; a proven root cause is not always available first. Do not keep repeating an unchanged deterministic failure without a reason, hide conflicting checks by retrying until one passes, or bypass a required guard. Safe diagnostic work can continue while an affected action remains blocked.
- Treat an unconfirmed action as an unknown outcome, not proof that nothing happened. Before repeating a consequential write or external action, inspect its actual state or use a verified mechanism that prevents duplicate effects. Preserve the original authorization’s scope. If the outcome cannot be resolved safely, report it and pause that action rather than resend blindly or claim success.
- Keep retries and recovery within the existing limits, permissions and stop controls, including across sessions or replacement workers. Protect the records needed for recovery from the component that may crash. Use a fresh process, isolated environment or rebuilt workspace when needed, rather than requiring one for every retry. Restore only within current authority, check what state actually survived, and make missing files or changed conditions visible; rebuilding must not undo a stop or revive expired authority.
- Preserve failure evidence and report retry results accurately. Do not reuse a failed result as a verified success, but useful diagnostics and checked partial results may be retained with their status. A valid empty result is not automatically a failure. A later passing run does not erase the earlier failure or prove it harmless; check what actually ran and apply the relevant acceptance criteria.

I would replace the draft’s fixed fresh-session recipe, mandatory component order, mandatory fresh process for every retry, mandatory raw-log handoff and blanket cache rule for failed or empty outputs with these requirements. Recovery tests should cover representative interruptions, stale checkpoints, changed dependencies, unknown action outcomes and exhausted limits, checking both preserved progress and safe stopping. No particular storage system, background service or automatic environment-rebuild mechanism is required.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only; the later Harness engineering decisions remain pending. Recovery grants no authority beyond the original authorization. Not yet recorded in the Atlas (theme closeout).
