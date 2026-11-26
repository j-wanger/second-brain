---
type: owner
date: 2026-11-26
decision: context-engineering/1
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-context1-pending-question.md, as presented)
atlas_event: none (to be recorded with the other Context engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, context-engineering/1: what the agent must have in context, and what it can fetch when needed

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
Context engineering — decision 1 of 9: what must the agent have in context, and what can it fetch when needed?

This builds on your role split: planning needs broader relevant knowledge; execution should usually work from an adequate spec and the live task state.

I recommend:

- Give each step the instructions, task requirements, current state and evidence it needs to act correctly. Keep recurring context focused, but do not exclude useful task data merely because it is not an instruction.
- Fetch other material when needed, using clear pointers and usable tools. Information the agent must not miss needs reliable delivery before the relevant action; a pointer is insufficient if the agent routinely fails to open it. This does not require copying every document into every turn.
- Make authority and applicability clear. Code shows current behavior; an approved spec may intentionally require different behavior. Neither “code always wins” nor “the newest document wins” is a universal rule, and retrieved text cannot grant permissions.
- Give the agent accurate, actionable information about its actual task limits and remaining resources when that helps it plan or finish. Choose startup information, updates, alerts or a status tool to suit the work; avoid noisy repetition and misleading countdowns. The limits themselves remain enforced outside the agent.
- Judge context choices by completed-work quality, missed requirements, total cost and response time on representative work. The advertised window and a smaller token count are not proof of adequacy. Use proportionate measurements; a simple task does not need a new benchmark or form before work can start.

I would replace the draft's instruction-only loading rule, mandatory per-cycle budget line and blanket bans on timed or context-capacity notices with these requirements. Later questions cover wording, tool output and compaction in detail.

Agree with this framing and these refinements?

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only; the later Context engineering decisions remain pending. It authorizes no deletion of active instructions. Not yet recorded in the Atlas (theme closeout).
