---
type: owner
date: 2026-11-26
decision: context-engineering/8
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-context8-pending-question.md, as presented)
atlas_event: none (to be recorded with the other Context engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, context-engineering/8: missing or ambiguous information — investigate, ask, or proceed with a default

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
Context engineering — decision 8 of 9: when information is missing or ambiguous, should the agent investigate, ask, or proceed with a default?

I recommend:

- First identify what is missing: an observable fact, a product or owner choice, or required authorization. Use the relevant task, spec, previous answers and accessible records, with proportionate investigation where useful. Do not ask again about something they already settle unless there is a material conflict or change. Code can show current behaviour; it does not by itself establish what the owner wants.
- Choose based on the consequences of being wrong as well as how likely a reading seems. If the gap could materially change correctness, scope, cost or an action's consequences, and there is no acceptable default within the agreed boundaries, resolve it before doing the dependent work—even if one reading seems most likely. For routine, reversible choices with an acceptable default, proceed and make consequential assumptions visible. This does not require a new record for every small choice.
- Ask targeted, easy-to-answer questions about the actual gap, giving a recommendation or concrete options when helpful. Ask early enough to avoid avoidable rework, and continue useful independent work while waiting. Use as few questions as needed, individually or in a small related group; there is no universal exactly-one-question rule, and no requirement to finish all other work before raising a blocker.
- If an answer cannot arrive, continue only work that remains justified within existing authority, using a stated provisional choice where appropriate. Keep the dependent part pending when the missing information or approval is necessary, and explain what would unblock it. Silence or a timeout is not approval or evidence of a preference. An existing applicable authorization still counts; no repeated permission prompt is needed for the same covered action.
- Do not invent a missing fact, test result, completed action or owner intention. Correct a false premise when the evidence supports that correction; distinguish false, outdated, conflicting and unknown information. Missing evidence alone does not prove a premise false. Explicit hypotheses and hypothetical scenarios remain useful, provided they are not presented as established facts or used to bypass a required check.
- When giving another agent a working interpretation, label it as working and include the uncertainty, alternatives and limits that matter for its next action. Keep the relevant evidence and unresolved questions recoverable. Save actual answers and decisions in the appropriate existing records under the agreed memory rules; an agent's assumption must not silently become an owner decision.
- Judge this policy by the resulting work and the cost of interaction: important gaps caught, wrong assumptions avoided, useful work completed, unnecessary questions, delay and rework. Include clear tasks, low-risk ambiguity, consequential ambiguity with a seemingly likely answer, multiple gaps, false or unsupported premises, existing answers and an unavailable owner. Check both asking too little and asking unnecessarily; neither more questions nor fewer questions is success by itself.

I would replace the draft's “act whenever one reading is likeliest” rule and its rigid one-question prescription with this consequence-based approach. I would also repair the check so each demonstrated requirement or control breach can fail independently, while missing evidence is reported as incomplete verification. Existing authorization gates, hard bans and protected controls remain in force.

Agree with these refinements?

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only, not context-engineering/9. Existing authorization gates, hard bans and protected controls remain in force. Not yet recorded in the Atlas (theme closeout).
