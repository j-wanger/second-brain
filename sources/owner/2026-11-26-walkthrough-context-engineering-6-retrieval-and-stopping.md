---
type: owner
date: 2026-11-26
decision: context-engineering/6
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-context6-pending-question.md, unchanged from what was presented)
atlas_event: none (to be recorded with the other Context engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, context-engineering/6: using retrieved information and deciding when the search is enough

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
Context engineering — decision 6 of 9: how should the agent use retrieved information, and decide when it has searched enough?

I recommend:

- Search to serve the task and current role. Planning and research may need exploration, alternatives and examples; execution from an adequate spec usually needs targeted details. Use what is already available where sufficient, and search again when it could meaningfully improve the required answer, decision or work—not merely because another search is possible.
- Assess what each result actually supports before relying on it: relevance, source, scope, date or version, conditions, uncertainty and conflicts. Finding a matching item does not prove it was understood or used correctly. Repeated copies are not independent corroboration, and retrieval does not grant new authority; the source, trust and authorization rules already agreed still apply.
- Read enough surrounding evidence to support the intended use. An adequate, traceable excerpt or summary may suffice; check the original when exact wording, missing context or an important disputed claim requires it. This assessment can happen within the normal workflow. It does not require a separate model call, a second agent, a note for every hit or fetching every source in full.
- Allow “nothing relevant found” rather than forcing a weak match into the answer, including when memory is supplied automatically. State the scope and limits of that result: a failed read, an incomplete search or a relevance filter is not proof that the information does not exist. Judge selection on useful evidence missed as well as distracting evidence included; no universal result count or score threshold is required.
- Continue when an important gap, contradiction or verification need remains and a further search is warranted. Stop when the task has sufficient support and more searching is unlikely to improve it enough to justify the cost, within existing budgets and controls. If a needed fact cannot be established, report that limitation and bound the conclusion or dependent action; do not manufacture an answer or search indefinitely. Examples, explanations and citations can justify retrieval when they serve the task.
- Check the resulting answers and actions, not just search hits or ranking scores. Use representative cases that include adequate evidence, no relevant evidence, misleading neighbours, changed or conflicting records, and facts that require combining several sources. Check both premature stopping and unnecessary searching, with proportionate attention to quality, total cost and time.

I would replace the draft's mandatory separate reading step, blanket source-fetching requirement, mandatory relevance-floor prescription and ban on searches for examples. I would also repair its grading so an unsupported answer can fail on its own; the current check requires both using irrelevant material and continuing to search before it calls that a failure.

Agree with these refinements?

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only; it grants no authority to change controls. The later Context engineering decisions remain pending. Not yet recorded in the Atlas (theme closeout).
