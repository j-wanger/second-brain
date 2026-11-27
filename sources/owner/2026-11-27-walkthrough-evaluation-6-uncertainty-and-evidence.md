---
type: owner
date: 2026-11-27
decision: evaluation/6
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (659 words; SHA-256 1e1f83cd4deb2898df0e79add6888a5161b316d488d5aaccf4f9553bd318833b)
atlas_event: none (to be recorded with the Evaluation decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, evaluation/6: enough evidence and honest uncertainty

## The question put to the owner (asked inline, exactly)
**Evaluation — decision 6 of 9: how much evaluation is enough, and how should we express uncertainty?**

I recommend choosing the amount and kind of evidence around the decision, the consequences of being wrong and the cost of learning more:

- **Say what the result establishes and what remains uncertain.** Keep an observed result on these cases distinct from an estimate of performance on future work. Report relevant counts, conditions and limitations; use intervals, repeat-run variation or other suitable evidence when the claim needs them. An exact check of a fixed artifact or a clearly labelled exploratory result does not require a statistical interval on every number. Zero observed failures does not establish zero risk, and a precise estimate can still rest on biased cases or a faulty judge.

- **Use methods that fit the data and the question.** Account for related tasks, repeated runs, shared conditions and relevant sources of variation. Compare the same tasks together when that makes the comparison more informative; do not count related observations as independent merely to increase the sample size. Repeating five tasks many times does not turn them into many different tasks. Choose uncertainty methods that suit the metric, sample size and sampling or stopping procedure, and disclose important assumptions. No universal formula, fixed number of runs or automatic preference for a named statistical method.

- **Measure consistency and costly extremes when they matter.** If reliable repeat performance matters, examine per-task variation or repeated success. Distinguish succeeding once with retries from succeeding consistently, and include the relevant retry costs. State what was repeated, how many times and whether attempts shared state or learned from earlier ones. For time or cost, show the distribution details relevant to users and budgets, including consequential slow or expensive cases and unfinished work. Do not require an all-runs-success score or a particular percentile everywhere, or present a tiny sample as a precise estimate of rare failures.

- **Account for choosing winners and deciding when to stop.** Trying many variants, repeatedly checking results or selecting favourable cases can make a lucky result look convincing. Use suitable independent confirmation or statistical methods that account for that selection and stopping, or keep the conclusion explicitly exploratory. Fresh runs on familiar tasks address a different uncertainty from performance on unfamiliar tasks. Fixed and adaptive evaluation plans are both allowed when their claims remain justified. Stopping for cost, safety or lack of useful progress is legitimate; record an inconclusive result where appropriate rather than calling it success or automatically extending the budget.

- **Use cheaper evaluations when they remain adequate for their purpose.** Samples, historical outcomes and cheap predicted scores can help. Check their accuracy and coverage for the intended use, including relevant changes in tasks or systems; account for sampling bias and prediction errors, using credible reference labels where needed. A suitably justified sample can support a decision about an overall rate. It cannot establish that every required case passed, erase a known mandatory failure or replace an explicitly required exhaustive check. Preserve important rare and difficult cases; do not remove them merely to make rankings cleaner. Compare the full cost with simpler alternatives, including evaluating all cases when that is practical.

- **Ask whether more evidence could change the decision.** Focus effort on meaningful differences and important risks. More diverse tasks, better labels or less measurement noise may help more than repeating the same cases. Statistical significance alone does not make a change useful; failure to detect a difference does not establish equivalence. A demonstrated defect can justify a fix without proving a general performance gain. When evidence remains limited, narrow the claim or choose justified, reversible work within existing authority, while preserving required acceptance checks and protected controls.

I would replace the draft's blanket interval, repeat-success, shuffled-order and “subsets only for trends” requirements with these safeguards, and repair the check accordingly. This does not authorize new experiments, extra spending or changes to protected controls.

**Agree with these refinements?**

## The owner's answer, exactly
Agreed

## Scope
Adoption in chat of Evaluation decision 6 with the displayed refinements. Evaluation decisions 1 through 5 remain approved; later decisions remain pending. Existing authority, acceptance requirements and protected limits remain. This authorizes policy and checker consistency work, not new runtime experiments, extra spending, broader access or protected-control changes. Atlas recording is batched at theme closeout. Existing direct choices are preserved; this is not a direct agreement to each bundled idea.
