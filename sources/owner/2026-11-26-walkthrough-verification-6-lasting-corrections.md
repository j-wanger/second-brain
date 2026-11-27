---
type: owner
date: 2026-11-26
decision: verification/6
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification6-pending-question.md, as displayed; 574 words, SHA-256 be199efe49ec2970c3aea8a1f3e28357204d04ecd9e3ebabda222c94794980b2)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/6: how lasting corrections change the way an agent works

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 6 of 11: how should lasting corrections change the way an agent works?**

I recommend making an agreed correction effective where it matters, using the simplest approach that meets the required reliability, rather than automatically adding another rule or blocking check.

In practice:

- **Preserve what the correction actually means.** Keep its source, intended outcome, scope, conditions and exceptions. Distinguish a standing instruction from a one-time request, an observation or an agent's proposed lesson. Use existing decisions and records where they suffice. A generated rule cannot invent requirements or authority. An explicitly required process step remains a requirement until appropriately changed.
- **Choose a proportionate way to make it work.** Clear guidance, a reminder at the relevant moment, a better tool default, an automated routine or a check may each be appropriate. Reuse existing mechanisms and add enforcement when the consequences or demonstrated need justify it; an extra step does not automatically need its own hook. For ordinary guidance, prose can remain the simpler adequate choice; the protected controls already agreed still require enforcement outside the agent, regardless of whether it usually follows instructions.
- **Place checks where they can affect the result.** Prevent a prohibited action before it happens; check an artifact or delivery when that is the appropriate point. Do not block every intermediate edit merely because unfinished work temporarily fails a completion requirement. Where order, omitted work or earlier actions matter, inspect enough state or history to establish the requirement. A rule covering writes must cover the relevant ways of writing, including workers and shell commands. A reminder or self-declared completion marker is not proof of enforcement; make missing or partial coverage visible.
- **Separate actual requirements from warning signals.** A reliable check of an agreed correctness, quality or style requirement can return work for repair or block acceptance where the agreed policy calls for it. A smell score, speculative concern or other unvalidated proxy does not become a requirement merely because a tool reports it. Such signals can remain advisory and prompt investigation; a demonstrated breach of a requirement should receive the appropriate treatment. The label “quality” neither exempts a check nor grants blocking authority. Required independent acceptance remains.
- **Check the check itself.** Verify that it faithfully expresses the rule, catches relevant violations and allows legitimate compliant and inapplicable cases. Assess missed violations, false blocks, effects on the actual task, delay and maintenance cost. Recheck its reliability when it changes, as already agreed. Measure the intended outcome, not just what the check directly suppresses. Keep useful guidance that prevents needless collisions with a guard.
- **Make correction loops bounded and usable.** A block should identify the violated requirement, relevant evidence and a permitted next step. The agent must be able to stop and accurately report incomplete or blocked work, pause for genuinely needed input, or continue safe diagnostics. Repeated blocks, timeouts or exhausted retries must not silently disable a required guard or release the forbidden action. Advisory failures remain accurately reported; protected-guard failures follow the fail-closed policy already agreed.

Changes to instructions and checks still follow the agreed admission, deletion and protected-control rules. Adding a check does not authorize relaxing those rules. Routine work within existing authority needs no additional permission prompt.

I would replace the draft's “every standing correction becomes a check” and “all quality detectors only advise” rules with these distinctions, while preserving required controls and the correction's actual intent.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of the sixth of the eleven verification decisions. Required controls and the correction's actual intent are preserved; the agreed admission, deletion and protected-control rules and the approved verification/1 to /5 stay in force; pending improving-the-harness decisions and verification/7 to /11 are not adopted. Not yet recorded in the Atlas (theme closeout).
