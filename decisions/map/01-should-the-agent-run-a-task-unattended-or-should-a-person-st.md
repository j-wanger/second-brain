---
id: map/1
theme: map
question: Should the agent run a task unattended, or should a person stay the author with the agent assisting?
principle: Delegate a task to an agent only when its result can be checked to the standard its cost of error requires; otherwise the person stays author and the agent assists.
check: 'For each task type the product runs with an agent, inspect: (a) a premise check quoting the owner''s request, recorded before work; (b) a recorded reason code cannot do it, or a code baseline it beat ([decision: "Which steps run as code rather than model calls?"]); and, for each type run without a person reviewing each result, (c) a named check on the result, (d) a written tolerance for wrong results tied to that task''s cost class (see [decision: "Which controls should an agent action get, given what it costs to get it wrong?"]) and (e) a dated, measured miss rate for that check within the tolerance; for each standing loop, (f) a record of the consecutive passing runs that promoted it and of its checker''s latest re-measurement. PASS: (a) and (b) for every agent task type, (c) to (e) for every unattended type, and every standing loop has (f), no level A action, and a checker not re-measured worse since promotion. PARTIAL: a check and measured miss rate exist but no written tolerance
  or the tolerance is not met, (a) or (b) is missing for some type, or a loop lacks its promotion record. GAP: any unattended task type has no check on its result, or a standing loop kept its rung after a level A action appeared in it or its checker re-measured worse.'
status: proposed
ideas:
- choose-the-work-mode
loose: []
audit: open
---
**Default:** Delegate a task to an agent only when its result can be checked to the standard its cost of error requires; otherwise the person stays author and the agent assists. Ask in order and stop at the first answer that settles the mode: if the premise is wrong, do not do the work; if code can do it, use code, not an agent; if the result cannot be checked to that standard, assist; otherwise delegate end to end, with the person reviewing results. Work that recurs earns a standing loop with no per-task review once it has a measured checker and has passed consistently over several runs (the run count is the owner's rule); it drops one rung when its checker re-measures worse or an irreversible (level A) action appears in it. No work is reserved for the person when it passes these gates. Judge a mode afterwards by rework and escaped defects, not time on the task. This settles who accepts the result, not per-action approval: [decision: "How is the agent contained during a run instead of approving each action?"], [decision: "Which actions still get a per-action gate?"] and [decision: "What counts as evidence for a verdict?"] apply in either mode.
**Why:** Owner policy with no measured findings behind the gate: an unattended result is accepted with nobody watching, so a result that cannot be checked goes through wrong however capable the agent is. Review of the work does not check its premise, and where code can do the work the mode is code. A mode is judged afterwards by rework and escaped defects, not by time on the task, since felt speed can be wrong in sign.
**Changes when:** None known yet: the question order, the checkability gate and the loop's run count are owner policy with no measured findings behind them, so they change by the owner's decision, not by this store's evidence.

## Open
- Checker: The check does not test 'Judge a mode afterwards by rework and escaped defects, not time on the task'. Nothing in (a) to (f) requires rework or escaped-defect records per mode.
- Checker: 'No work is reserved for the person when it passes these gates' has no test. A product that keeps checkable work with the person passes.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
