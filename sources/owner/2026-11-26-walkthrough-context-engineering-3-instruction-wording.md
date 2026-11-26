---
type: owner
date: 2026-11-26
decision: context-engineering/3
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-context3-pending-question.md, unchanged from what was presented)
atlas_event: none (to be recorded with the other Context engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, context-engineering/3: wording instructions so the agent applies them correctly

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
Context engineering — decision 3 of 9: how should instructions be worded so the agent applies them correctly?

I recommend:

- Write for the intended behavior and task, not only for a past failure. State the relevant conditions, desired result and important constraints plainly, using consistent terms. Use an action rule, prohibition, required field, template or procedure where it helps; do not prescribe detailed steps when a clear outcome leaves useful room for judgment.
- Make examples consistent with what they are teaching. Recommended examples should follow the applicable rules. Clearly labelled incorrect examples may show what to avoid and why; a historical example or test input must not silently become a recommendation.
- Make important guidance easy to find before the relevant action. Choose placement, emphasis and repetition to support understanding and reliable use. There is no universal best position, sentence pattern or capitalization rule; meaningful reminders, literal identifiers and justified emphasis remain allowed.
- Make consequential factual claims checkable. Numbers, limits and thresholds should carry the units, conditions and source or verification path needed for their use. A value written in an instruction is not automatically correct, current or authorized.
- When results fall short, diagnose what is missing or wrong: the requirement, evidence, tools, capability or instruction itself. A clearer output requirement or verification step may help; simply asking the model to “think harder” is not proof of a fix. Useful reasoning strategies remain available.
- Judge reusable instructions on representative behavior, including a fresh reader or agent that lacks the author's conversation. Check the intended result and important failure cases. Do not cut guidance merely because the model appears to know the general topic; exact details and qualifiers may still matter. Checks remain proportionate and follow the deletion and acceptance rules already agreed.

I would replace the draft's absolute rules on placement, capitalization, repetition and sentence structure, its failure-only framing, and its arbitrary “ten lines, up to two misses” grading with these requirements. Clearly labelled negative examples should pass; examples that misleadingly teach the wrong behavior should fail.

Agree with these refinements?

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only; it approves no particular instruction cut. The later Context engineering decisions remain pending. Not yet recorded in the Atlas (theme closeout).
