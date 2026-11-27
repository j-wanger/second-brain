---
type: owner
date: 2026-11-27
decision: evaluation/3
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (657 words; SHA-256 39b8d12e19a88911f7981c5b165629e79cba0064151871983b9f3075e49d47c1)
atlas_event: none (to be recorded with the Evaluation decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, evaluation/3: measuring and reporting what matters

## The question put to the owner (asked inline, exactly)
**Evaluation — decision 3 of 9: what should we measure, and how should we report it?**

I recommend choosing measures that show whether the product delivers what matters, with enough detail to understand failures and trade-offs:

- **Start with the intended result and its required constraints.** Measure what the system must accomplish and what it must preserve or avoid. Success might mean a useful answer, a working artifact, or an appropriate refusal, clarification or decision to do nothing. Empty work must not earn credit when useful work was required. Safety and permission requirements remain binding; a high score elsewhere cannot compensate for breaching them. A safety evaluation may focus directly on prevention, with useful permitted behaviour checked too.

- **Use the kind of task and output the product actually has.** Open-ended work needs evaluation of the produced work. Multiple-choice or other constrained tasks are legitimate when the real decision has that form, or as clearly scoped diagnostics. Do not present success with answer hints or isolated steps as proof of unaided, complete-workflow success. Where probabilities or confidence estimates matter, assess their reliability as well as the selected answer; no mandatory probability output for every agent.

- **Judge work at the points where it matters.** Check the final deliverable and what must still hold then; an earlier passing version does not establish that the delivered version works. Also retain relevant intermediate obligations, regressions and harmful actions—a later repair does not erase them. Ordinary internal revision is not automatically a failure. For decisions made over time, distinguish what could reasonably be decided from information available then from the outcome learned later. Later evidence can establish what happened, but must not be presented as information the agent had. Label simulations and hypothetical alternative outcomes, including their assumptions. For memory, test the relevant stages of adding, retrieving, updating and retiring knowledge, including existing records and changed facts; one new fact carried across sessions proves only that limited case.

- **Make the calculation understandable.** Define what is counted, the unit, denominator, matching rule and relevant tool or rubric version. State how partial results, skipped work, timeouts, errors and missing evidence count; distinguish untested, unknown and inapplicable from success. Keep conditions and important exclusions visible. Use suitable simple baselines where they help interpret a score, and show consequential misses and false alarms when a common class could dominate the average. Changed definitions need reconciliation or a clear limit on comparisons, rather than silent mixing.

- **Show important differences while allowing useful summaries.** Report relevant task groups, requirements and dimensions separately where a total would hide a weakness or trade-off. An overall or weighted score can still help when its purpose, components and weights are justified and visible, with important component failures retained. It cannot trade away a mandatory requirement. Avoid duplicating the same penalty or treating correlated evidence as independent. One defect may legitimately affect several dimensions; explain those effects rather than forcing every defect into exactly one category.

- **Choose diagnostics for the decisions they help make.** Feedback rounds, human assistance, resource use, repeated work, code efficiency and maintainability can explain an outcome or reveal a product requirement that a pass rate missed. Preserve failed and unfinished work when reporting effort; fewer rounds or smaller code alone do not prove improvement. Read events and repeated calls are clues, not automatic proof of waste. Validate important proxy measures and keep their limits visible. If performance, maintainability or a process requirement is part of the intended result, evaluate it as such. Otherwise, add diagnostics where useful; no compulsory extra metric, per-item model call, tracker or fixed code-quality formula. A diagnostic may still help explain or repair a problem even when it does not change a ranking.

I would replace the draft's blanket bans on combined scores and multiple-choice tasks, its mandatory diagnostic, and its rule assigning each defect to only one dimension with these requirements, and repair the check accordingly.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Evaluation decision 3 with the displayed refinements. Evaluation decisions 1 and 2 remain approved; later decisions remain pending. Existing authority, acceptance requirements and protected limits remain. This authorizes policy and checker consistency work, not new runtime experiments or protected-control changes. Atlas recording is batched at theme closeout.
