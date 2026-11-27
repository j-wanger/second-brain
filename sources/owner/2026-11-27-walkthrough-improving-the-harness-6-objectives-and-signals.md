---
type: owner
date: 2026-11-27
decision: improving-the-harness/6
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (666 words; SHA-256 f2f551253e48372bdfaaecaa5d07353c6667f7ad51b29c983ecad3de17476715)
atlas_event: none (to be recorded with the Improving the harness decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, improving-the-harness/6: optimization signals and intended outcomes

## The question put to the owner (asked inline, exactly)
**Improving the harness — decision 6 of 8: what should the system optimize for, and how do we keep its scores aligned with the intended outcome?**

A reward, ranking or rejection rule can steer behaviour. I recommend choosing those signals for the work we want, checking their limitations and preserving requirements that cannot be traded away.

- **Start with the intended outcome and allowed tradeoffs.** Quality, reliability, cost, response time and other product needs may all matter. Make clear what each signal represents, whether it guides exploration or decides acceptance, and which requirements remain mandatory. A weighted score cannot compensate for a prohibited action or a failed mandatory requirement. A measure does not become the goal merely because it is easy to compute.

- **Use signals whose evidence fits their purpose.** Tests, model judgments, detectors, rubrics and structural measures can each be useful. A faithful, reliable check of an agreed requirement may block or return work where the agreed policy calls for it. A smell count or speculative quality score does not acquire that authority automatically. Check relevant validity, missed failures, false alarms and task effects; an accuracy number or correlation alone may not establish fitness for the intended use. Uncertain signals can support investigation or a separately authorized exploratory trial, with limitations explicit; they cannot substitute for required acceptance or create a new requirement.

- **Account for the pressure that optimization puts on a measure.** Training, candidate selection, repeated retries and responding to feedback can teach the system to satisfy a checker while missing the real goal, including hiding behaviour from a detector. A detector may contribute to an objective when its use is justified and checked; it need not always be only an alarm. Preserve independent evidence adequate to the outcome claim and examine relevant unflagged as well as flagged cases. Fewer alerts alone do not prove less harm, and a disappearing finding does not prove the problem was fixed. Conversely, optimizing a legitimate quality criterion is not automatically gaming.

- **Keep checks trustworthy as the system changes.** Preserve the relevant versions, conditions and evidence behind scores. Remeasure a changed check's reliability and reassess applicability when the agent, task or environment changes. Do not mix results from materially different evaluators as if they were directly comparable; rescore, reconcile or qualify the comparison as appropriate, without erasing the original records. Judge updates against the requirements and credible evidence, not merely whether they make the agent's score rise. Existing admission and protected-control rules govern changes; the optimizer cannot approve its own judge or weaken its own guard.

- **Choose feedback detail and credit assignment for the actual decision.** Binary results are valid for genuinely binary requirements; graded or continuous feedback can reveal useful distinctions when those distinctions are meaningful and reliably judged. Neither three grades nor any finer scale guarantees resistance to gaming, and missing or uncertain evidence must not be silently converted into a successful grade. An episode's success does not establish that every call helped. Step-level or call-versus-skip evidence may help when that attribution matters, but is not mandatory for every workflow and can mislead if the state, alternatives or time horizon are wrong. Do not reward activity merely for occurring.

- **Make cost incentives respect useful work.** Penalizing turns or tokens, comparing equally successful candidates, quality floors and joint quality–cost selection are possible designs. Choose the approach for the permitted tradeoff and full relevant cost, including retries, checking and maintenance. No universal rule limits cost comparisons to equal reward tiers. A short run that stops before doing the work is not automatically efficient; necessary checking or recovery must not be discouraged merely because it consumes resources.

I would replace the draft's blanket detector exclusion, mandatory three-grade scale and fixed call-credit or same-tier cost rules with these requirements, and repair the check. Keep the independent acceptance, access and protected-control boundaries already agreed. This approves the policy, not a new optimization run, reward deployment, extra spending or change to protected controls.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Improving the harness decision 6 with the displayed refinements. Optimize intended outcomes and allowed tradeoffs; signals must fit their purpose and cannot create requirements or replace mandatory acceptance. Reliable checks of agreed requirements may gate; justified detectors may contribute to an objective with independent evidence and attention to adaptation, relevant misses and false alarms. Preserve evaluator versions and original records; reconcile changes and remeasure reliability. Feedback detail and credit assignment fit the decision, with no universal three-grade or call-level rule; cost incentives respect useful work and permitted tradeoffs, with no mandatory same-tier-only comparison. Existing independent acceptance, access, admission and protected-control boundaries remain. This authorizes policy/checker consistency work, not a new optimization run, reward deployment, spending or protected-control change. Later decisions remain pending. Atlas recording stays batched at theme closeout. Existing direct choices are preserved; this is not direct agreement to each bundled idea.
