---
type: owner
date: 2026-11-26
decision: context-engineering/9
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-context9-pending-question.md, as presented)
atlas_event: none (to be recorded with the other Context engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, context-engineering/9: repairing misleading instructions when evidence about their effects is limited

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
Context engineering — decision 9 of 9: how should misleading instructions be repaired when evidence about their effects is limited?

I recommend:

- Start with the intended behaviour and what the wording actually gets wrong. Distinguish a misleading cue, a contradiction, missing guidance and a necessary condition or exception. If the cause is uncertain, treat it as a hypothesis; do not claim the wording caused a failure merely because both appeared in one run.
- Fix misleading wording at its source where practical. Removal or rewording may be the simplest adequate repair; adding guidance is appropriate when something necessary is missing or an explanation resolves the problem. Avoid piling conflicting instructions on top of an unresolved contradiction. Mentioning a tool or forbidden action is not automatically a defect: sometimes the agent needs that explicit boundary.
- Treat removals, rewrites and additions as changes that can alter behaviour. Fewer words do not prove an improvement, and removing text can lose a constraint or change what the agent does. Check the intended improvement and the requirements and useful guidance that must survive; task success alone is insufficient if the change breaks a required constraint.
- Keep the editing controls already agreed. A cut to ordinary instruction text needs an authorized person's approval OR recorded behaviour checks covering hard tasks and a weaker model, together with applicable acceptance. Existing valid authorization counts. Rewrites cannot bypass that rule, and protected permissions, guards, budgets and other controls keep their separate authorized path. This decision approves the policy, not any particular cut or live change.
- Match the evidence to the change and its consequences. Where a useful behaviour comparison is feasible, use it to assess the candidate and relevant regressions. If no suitable measurement is available, state that limitation and use only the review and authorization paths the existing rules permit; neither removal nor addition becomes proven safe by default. Keep the reason and outcome traceable in existing records or grouped notes, without demanding a failure history or a new form for every edit.

I would replace the draft's unconditional preference for removal with this conditional preference for repairing the source of the problem. I would explicitly reject the underlying idea's claim that removal cannot induce new behaviour, while preserving its original record as history. Its supporting examples are limited and do not establish that removal always beats rewording or addition.

I would also repair the check: judge the actual edit, retained requirements and applicable authorization, rather than count added lines or require a separate failure note for every change. A candidate defect caught before activation is a successful review path; an applied requirement or control breach can fail on its own, and missing evidence remains incomplete verification.

Agree with these refinements?

## The owner's answer, exactly
yes

## Scope
Adoption in chat of this decision's policy, including the explicit rejection of the claim in remove-false-cue-before-adding-instruction that removal cannot induce new behaviour, with that idea's original record kept as history. It approves no particular cut or live change. Not yet recorded in the Atlas (theme closeout).
