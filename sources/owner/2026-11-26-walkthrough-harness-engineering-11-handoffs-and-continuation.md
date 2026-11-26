---
type: owner
date: 2026-11-26
decision: harness-engineering/11
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness11-pending-question.md, as displayed)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/11: what an agent receives when it helps with or takes over existing work

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 11 of 11: what should an agent receive when it helps with or takes over existing work?**

I recommend giving the receiving agent what its role needs to continue correctly, with explicit responsibility and the relevant decisions, evidence and controls preserved.

In practice:

- Make the responsibility clear. A specialist handling a bounded subtask can return findings or a candidate result while the caller remains responsible for the overall task. A successor taking over needs to know what it now owns, what other work continues and who will check and integrate the result. Tools, messages or shared records can support either arrangement; no particular framework or calling mechanism is required. Preserve the ownership and independent acceptance rules we already agreed.
- Carry the current objective and relevant requirements, decisions and rationale, constraints, work already completed, outstanding work, verification status, unresolved failures or blockers, and the next useful step. Include the versions, locations and in-flight operations needed to act safely. Existing records can supply this; no new handoff form or duplicate summary is required for every transfer. A missing report must not become “nothing was found,” an untested result must not become verified, and a blocker must not become an optional caveat merely because its wording was shortened.
- Fit context to the role, as agreed for memory. Planning may need broader principles, rationale and alternatives. Implementation from an adequate current specification can use that specification and the task artifacts without rereading the whole planning history. Independent review may need the relevant original intent and evidence. Use a sufficient brief, sourced summary, selected history, exact excerpts or a full trace as appropriate. Preserve the meaning and force of requirements; use original wording when that matters. Neither verbatim copying nor a source link alone proves a handoff is faithful or sufficient.
- Keep a usable path to the relevant originals needed for checking and recovery, within access and retention rules. Make missing, inaccessible, truncated or uncertain material visible and resolve gaps before dependent work when necessary. Preserve who said or observed what, how conclusions were derived and what remains proposed or disputed. A summary is not an original user message, and prior agent output is not automatically truth or permission. Authentic decisions and still-applicable authorizations remain usable through the agreed path; transferring them does not broaden their scope or require asking again merely because the agent changed.
- Reconcile the handoff with actual work before continuing. Check relevant current state, pending actions and ownership so the successor does not repeat an uncertain external action, overwrite newer work or accept an obsolete check result. Keep shared budgets, stop conditions, access restrictions and required guards effective across the transfer. For a planned handoff, preserve usable continuation state before releasing what is still needed; after an unexpected interruption, recover what can be established and label what cannot. Respect the receiving system’s supported message and tool formats without inventing missing records or assuming opaque state is portable. Hidden reasoning need not be exposed or permanently stored.
- Choose how much history to carry by task usefulness, quality, recovery effort, total cost and delay. Model strength alone determines neither whether to discard history nor whether to copy it all. When a run is fixated, diagnose and choose a proportionate recovery instead of requiring a short-note restart. Keep the records needed to understand failures even when they are omitted from the next call’s working context.

The check should examine what the receiving agent actually does, including repeated handoffs, changed requirements, lost qualifiers, unavailable evidence and interrupted actions. Accurate summaries and sufficient existing specifications should pass; blindly copied transcripts should not pass when they lose meaning, access boundaries or current state.

This replaces the draft’s mandatory full trace, model-strength exceptions and fixed specialist/checker setup. Detailed reviewer design remains for the verification theme. It does not authorize deleting records or changing permissions.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision, the last of the eleven Harness engineering decisions. Detailed reviewer design stays with the verification theme. This does not authorize deleting records or changing permissions. Not yet recorded in the Atlas (theme closeout).
