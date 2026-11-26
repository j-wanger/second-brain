---
type: owner
date: 2026-11-26
decision: harness-engineering/3
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness3-pending-question.md, as displayed)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/3: how much of an agent's working method to prescribe

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 3 of 11: how much of an agent’s working method should we prescribe?**

I recommend choosing the simplest workflow that meets the product’s needs. That may be an agent choosing its next steps, a fixed sequence, or a mixture.

In practice:

- Give the agent a clear outcome, relevant information, working boundaries and acceptance criteria. For investigation where the useful route is not known in advance, let it adapt its searches, experiments and working plan within those boundaries. Judge capability on the actual task and environment; a model’s reputation alone does not establish that it can work reliably without guidance.
- Keep steps whose order or independence matters. Dependencies, required checks, authorization, safe execution and any required independent acceptance remain enforced. They do not need an experiment against an unrestricted agent to justify their existence. Freedom to investigate does not let an agent remove its own controls, skip acceptance or declare the task complete merely because it finished its plan.
- Add structure for a concrete reason: a known procedure, reliability, coordination, recovery, lower total cost or a useful delivery requirement. Plans, stages and specialist roles are options, not automatic necessities or automatic mistakes. Use guidance where flexibility is useful and enforce actual prerequisites where required; an agent may revise its working plan within existing authority without silently changing the requirements.
- Compare reasonable alternatives when the design choice matters. Assess required quality, missed requirements, reliability, total cost, response time and maintenance under comparable tasks and constraints. Existing experience or a prototype can inform the choice; no new measured comparison is required for every prescribed step. Label untested benefits and revisit the design when relevant evidence, tasks, tools or model behaviour changes. Simplifying must preserve what the product needs to do; fewer stages or lower cost alone do not prove improvement.
- Choose useful units of work and generation. Keep related context and dependencies together when that helps; split work when it improves checking, recovery, coordination or handling of resource limits. A whole module, a small change or an incremental result can each be appropriate. Context limits do not automatically require a fresh session for every unit, and batching work must not bypass required checks or acceptance. The later recovery decision covers how progress survives interruptions.
- Use an existing artifact or an initial draft when it helps, keeping its source and status clear. A draft may save effort, but can also anchor the agent to a poor approach; it should be checked and may be revised or discarded within existing authority. Do not require a separate model call to create a seed for every task, or mistake a supplied draft for verified evidence or an approved design.

I would replace the draft’s blanket preference for unscripted investigation, its measured-comparison requirement for prescribed steps and its automatic workflow exceptions with this task-dependent approach. The check should assess whether the chosen structure works and preserves the agreed requirements, including both useful flexibility and useful procedure. Missing verification stays distinct from a demonstrated breach.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only; the later Harness engineering decisions remain pending. Freedom to investigate grants no authority to remove controls or skip acceptance. Not yet recorded in the Atlas (theme closeout).
