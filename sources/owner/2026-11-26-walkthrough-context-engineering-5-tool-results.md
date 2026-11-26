---
type: owner
date: 2026-11-26
decision: context-engineering/5
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-context5-pending-question.md, unchanged from what was presented)
atlas_event: none (to be recorded with the other Context engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, context-engineering/5: presenting tool results without losing what the agent needs or overstating what they prove

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
Context engineering — decision 5 of 9: how should tool results be presented without losing what the agent needs or overstating what they prove?

I recommend:

- Use the form the task needs: full output, an exact excerpt, structured results, a summary or a targeted view. Reduce bulky material when that helps, while keeping the information needed for correct work. Small or already useful output can pass through unchanged; shorter is not automatically better.
- Preserve important results and qualifications, including failures, relevant warnings, exceptions, units, identifiers and uncertainty. Keep execution status clear: success with no matches differs from a failed, timed-out, unavailable or unrun operation. A filtered view must not imply that omitted checks passed or that an estimate is exact.
- Make meaningful limits visible to the agent: what was searched or checked, filtering, incomplete indexing, pagination, truncation and estimates. Use readable text or structured fields the agent actually receives. State known omissions and how to get more detail; do not invent a count or claim completeness when it is unknown. Qualifications must survive later summaries and calculations too.
- Keep a usable route to the relevant original or additional detail where the task needs it, under the agreed access and retention rules. This may be a saved result, source reference, another page or a safe targeted read. If recovery is unavailable, say so and limit the conclusion or dependent action accordingly. Recovering output should not silently repeat a consequential operation.
- Shape the model's view without silently changing the underlying operation, machine-consumed results, exit status or evidence record. Retrieved and summarized material keeps its source and trust status; it cannot grant authority or bypass a required guard. The memory rules already agreed still govern memory results.
- Check recurring reducers and tool interfaces on representative tasks and important failure cases, including whether needed information survives and can be recovered. Judge work quality, missed requirements, confident errors, total cost and time—including extra retrieval and retries. Comparing the next action under raw and reduced output can help diagnose a change, but matching actions does not prove correctness, and a different valid action is not automatically a failure. Checks remain proportionate.

I would replace mandatory reduction, the inconsistent grading of silent cuts and lost errors, and the “same next action or return raw text” rule. A suitable full result should pass; silently losing decisive information or presenting incomplete evidence as complete should fail. If a shortened view is inadequate, use a fuller or better-targeted view within the existing limits.

Agree with these refinements?

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only; it grants no authority to change instructions or controls. The later Context engineering decisions remain pending. Not yet recorded in the Atlas (theme closeout).
