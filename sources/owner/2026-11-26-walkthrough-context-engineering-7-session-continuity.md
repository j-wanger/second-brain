---
type: owner
date: 2026-11-26
decision: context-engineering/7
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-context7-pending-question.md, unchanged from what was presented)
atlas_event: none (to be recorded with the other Context engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, context-engineering/7: changing context in a long session without losing the work or its boundaries

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
Context engineering — decision 7 of 9: how should context change during a long session without losing the work or its boundaries?

I recommend:

- Separate the working context from the record of what happened. The next model call may use an updated view, a summary or selected history within existing authority. Preserve the originals needed for evidence and recovery under the agreed retention rules, and make transformations traceable. A summary must not masquerade as an original message, invent an action or result, or turn untrusted material into an instruction or approval.
- Before deliberately dropping context that is still needed, ensure the continuation state is saved and usable. Depending on the task, this includes the goal, relevant requirements and decisions, completed and pending work, verification status, unresolved failures, important findings and the next step, with references where sufficient. Existing current records can satisfy this; no duplicate write or new handoff form is needed for every cut. On resume, reconcile that state with actual work and pending operations before repeating actions or claiming completion. After an unexpected interruption, mark what cannot be recovered instead of guessing.
- Coordinate context limits, output limits and compaction triggers using compatible, current measurements and clear allowances. Distinguish the current request's size from cumulative usage; leave room to finish the next step and recover. Different limits may need different units or thresholds, but they must work together without silently dropping necessary output or leaving the agent stuck. Required limits and stop controls remain enforced outside the model.
- Preserve the message, tool-call and continuation structure that the actual model interface requires. Use supported transformations when changing models or providers; do not invent missing state or imply an opaque checkpoint is portable without checking. There is no blanket requirement to expose or permanently store a model's hidden reasoning.
- When work stalls or repeats a failing approach, diagnose the cause and choose a proportionate recovery: revise the plan, retrieve missing evidence, adjust the working context, or restart with a useful continuation note. A reset is an option, not an automatic response after a fixed number of attempts; compaction or continued work may be appropriate. Preserve useful completed work and unresolved failures. A restart does not renew authorization, reset budgets or remove a stop condition.
- Keep stable prompt structure where it improves caching without sacrificing correctness or current information. Necessary updates may break the cache; arbitrary wording variation is not required. Fixed rules, task-based choices and learned context policies are all options. Choose added machinery for a needed capability or a meaningful improvement supported by proportionate evidence, including its full cost and maintenance.
- Check what the resumed agent actually does: whether required information remains available, decisions and constraints survive, completed work is recognized and new work is correct. Include repeated compaction, changed state and interrupted operations where relevant. Judge quality, recovery effort, total cost and time; saved text, a successful write or cache hits alone do not prove continuity. Report which parts the product controls and which depend on the host, without claiming untested host behavior.

I would replace the draft's absolute unchanged-history rule, mandatory new write before every drop, single-number requirement and default reset-for-fixation rule with these requirements. Existing memory, instruction-deletion, admission and protected-control rules still apply; this policy does not authorize deleting records or weakening controls.

Agree with these refinements?

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only, not context-engineering/8 or /9. It authorizes no deletion of records and no weakening of controls. Not yet recorded in the Atlas (theme closeout).
