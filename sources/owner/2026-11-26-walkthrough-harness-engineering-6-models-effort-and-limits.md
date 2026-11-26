---
type: owner
date: 2026-11-26
decision: harness-engineering/6
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness6-pending-question.md, as displayed)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/6: how models, effort and run limits are chosen for each kind of work

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 6 of 11: how should we choose models, effort and run limits for each kind of work?**

I recommend the simplest setup that meets the work’s quality and timing needs within its authorized budget, using evidence proportionate to the consequences of being wrong.

In practice:

- Choose models and effort by the task and role: required judgment, reliability, response time and total cost. Neither the strongest nor the cheapest model everywhere is the rule. Existing evidence and reasonable provisional defaults can get work started; no new experiment is required before every choice. Higher-stakes or uncertain changes need stronger evidence. Model and provider choices stay within the agreed access and data boundaries.
- Use a fixed setup, routing between models, extra attempts or mixed models when they earn their cost. Compare suitable simpler alternatives on representative work, including difficult cases, failures and unfinished runs. Check helpers through their downstream results: a cheap summary can make the whole task worse. Different model families or strengths may work together; judge the combination rather than requiring them to match.
- Select attempts or escalate using checks actually available during the work. A benchmark’s hidden answer cannot stand in for a real-world checker. Distinguish generating a correct candidate from choosing it, and count failed attempts, checking and coordination in the cost. Reassess after model, task or workflow changes; use a suitable fallback or report that required quality cannot be established.
- Set limits to fit the task, stakes and available budget. Consider steps, tokens, money, retries and elapsed time where relevant, including waiting and delegated work. Working-time allowances alone do not bound elapsed time. Learn from successful, failed and capped runs; no fixed percentile of successful runs is universal. Leave room for required checks, saving progress and reporting. With sparse evidence, use explicit provisional limits and bounded trials.
- Keep protected budgets, caps and stop controls enforced outside the agent, shared across workers, retries and restarts. Within those limits and the approved task, execution may choose effort, allocate remaining resources or finish early. Cost estimates are uncertain planning information, not permission to extend limits or proof a task is impossible. Changing protected limits still needs your authorization and the separate application path already agreed; existing applicable authorization counts without asking again. The improvement loop cannot approve or apply those changes itself.
- Set response-time goals by when results remain useful, including slow cases. Work can need timely delivery without racing a person, and a later result is not automatically worthless. Keep required controls and acceptance checks even under time pressure. Report delays, unfinished results or useful labelled suggestions honestly; recheck conditions before applying a potentially stale result.
- Use caching, parallel work or overlapping work with generation when expected benefit justifies total cost. Speculative work must already be authorized and safe even if never needed; being read-only or reversible alone is insufficient. Preserve limits, inspection requirements and data boundaries, accounting for changed state. Check provider behavior where needed; an accepted request proves neither unlimited capacity nor permission to raise a protected cap.

I would replace the draft’s strongest-model default, mandatory fixed effort without a validated router, successful-run percentile rule, alert-only use of estimates and blanket claim that late work has no value with these requirements. The check should verify both useful completion within the agreed limits and safe handling of exhausted budgets, unreliable estimates and failed selection. This does not require a new monitoring service or a benchmark for every small task.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only; the later Harness engineering decisions remain pending. A cost estimate or a provider's acceptance grants no authority to raise a protected limit. Not yet recorded in the Atlas (theme closeout).
