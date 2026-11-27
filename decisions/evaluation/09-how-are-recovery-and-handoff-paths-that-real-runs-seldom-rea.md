---
id: evaluation/9
theme: evaluation
question: How are recovery and handoff paths that real runs seldom reach evaluated?
principle: 'Force the paths a capable agent seldom enters: plant a fault the product''s own check must catch, and score a successor resuming half-done work beside uninterrupted solve rate.'
check: 'Inspect the task list and one run log per forced task. PASS: at least one task plants a fault the product''s own check catches, and the log shows the agent (not a harness-side injector) ran the recovery; and, if the product ever hands over work, one task scores a successor on frozen half-done work, reporting solve rate and events or tokens beside the uninterrupted rate. PARTIAL: only one of the two exists where both apply, or the recovery is performed by the harness. GAP: neither exists. Not applicable for resumption: the product never hands over work.'
status: proposed
ideas:
- plant-a-fault-to-run-the-recovery-path
- score-resumption-after-handoff
loose: []
audit: passes
---
**Default:** Force the paths a capable agent seldom enters: plant a fault the product's own check must catch, and score a successor resuming half-done work beside uninterrupted solve rate. The planted fault is plausible and one the agent will not notice while working, so the agent, not the harness, performs the recovery; a harness that rolls the recovery itself measures its own dice. For resumption, freeze the work at handoff points and report the successor's solve rate and the events and tokens it spends. These tasks do not wait for a failure category under [decision: "Where do evaluators and eval tasks come from?"].
**Why:** A capable agent usually passes on its first try, so its verify-and-fix path rarely runs and real failed traces seldom show it; one test drive planted a pre-existing bug so verification failed and the fixer and retry ran (unmeasured). Real work is paused and handed over, and that cost is invisible to single-run scores; one benchmark froze repos at handoff points in 75 SWE-bench tasks to measure it.
**Changes when:** Real runs already enter the recovery path often (the agent regularly fails its first try; inferred from the idea's premise): read failures cover it and planted faults add less. The product never pauses or hands over work: resumption scoring does not apply.

## Open
- Cross-reference note 2026-11-26: [decision: "Where do evaluators and eval tasks come from?"] is now owner-approved in chat (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; not yet recorded in the Atlas). It no longer builds evaluation from failure categories: cases come from requirements and relevant experience together, and important risks and new capabilities can be tested before a production failure. This decision's sentence that these tasks do not wait for a failure category under it is unchanged and still holds; nothing of this pending decision is adopted there.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
