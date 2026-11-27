---
type: owner
date: 2026-11-26
decision: verification/1
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification1-pending-question.md, as displayed; 565 words, SHA-256 5b2f19748cc8335d6ba5482c4a64dac44b562ea98a5ee46b2bd1b8fcd262486a)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/1: what must be established before work starts, and what counts as done

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 1 of 11: what must be established before work starts, and what counts as done?**

I recommend defining success from the intended outcome and agreed constraints, then checking the actual result against them.

In practice:

- Check that the work serves the request and the project's purpose. Use your actual instructions, settled decisions and relevant evidence; distinguish them from an agent's assumptions. A technically correct addition can still be unnecessary, and a smaller implementation can still lose a capability the product needs. Consider an existing solution, a simpler change or leaving things alone where relevant. Passing tests, fewer lines or more machinery alone does not establish that the work was worth doing.
- Establish the relevant outcome, scope and how success will be checked before implementation. An adequate existing request, specification or task record can supply this; no new document, negotiation between two agents or repeated owner approval is required for every task. Investigation can establish what needs doing before committing to a solution. Resolve material gaps before dependent work under the ambiguity policy already agreed; use justified defaults for routine choices within existing authority.
- Include the behavior and constraints that must survive the change, alongside what should improve. Keep required access boundaries, authorization, checks and independent acceptance in force. A predicted file list can help expose surprises, but it is neither proof of correct scope nor permission to change every listed file. A necessary change outside a prediction may be justified within the authorized task; unrelated changes inside the list still need scrutiny. Explicit access restrictions remain restrictions.
- Look for consequential cases the request leaves unstated: affected callers, neighboring behavior, important inputs, failures and invariants. Do this proportionately to the task and cost of error. A checklist, examples, investigation or independent review can help; no particular prompt, minimum number of cases or speculative review ritual is mandatory. Do not turn every conceivable concern into a new requirement. New product choices still follow the agreed path for resolving uncertainty.
- Plan how to establish completeness when the change spans several places. Use an appropriate inventory, search, structural check or other evidence, and inspect relevant places beyond the immediate edit. A search returning no old wording proves only what that search can detect; it does not prove that behavior survived or the intended outcome was achieved. Check both the requested change and the important behavior it must preserve.
- Keep the acceptance basis current when requirements or relevant facts change. Record consequential changes and their reasons in the existing records, retain the earlier basis, and recheck affected work. An agent may refine implementation details within its authority; it cannot invent an owner decision, relax a protected control or rewrite a failed requirement merely to declare success. At completion, distinguish what is verified, partial, blocked or untested, with evidence appropriate to the claim. A polished report is not a substitute for the required result.

The check should examine representative tasks and their actual outcomes, including misleading premises, omissions, legitimate scope discoveries, changed requirements and unnecessary additions. A clear existing specification should pass without another form; a fully completed checklist should fail when the work violates the intent or loses required behavior.

This replaces the draft's mandatory maker–checker negotiation, universal declared-file list and fixed five-task sample with proportionate checks. Detailed reviewer design and acceptance-test separation remain for later decisions.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of the first of the eleven verification decisions. Detailed reviewer design and acceptance-test separation stay with later verification decisions. The approved map/1, context-engineering/8 and harness-engineering controls stay in force. Not yet recorded in the Atlas (theme closeout).
