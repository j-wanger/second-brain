---
repo: sjarmak__engineering-reliable-coding-agents
url: https://github.com/sjarmak/engineering-reliable-coding-agents
commit: 637d867f4ebd17f2b1b5c5996bbfd98c9c8d2d07
studied: 2026-11-16
files_read: [README.md, protocols/evaluation-comparison.md, protocols/minimum-reliability-pass.md, protocols/authority-boundary-test.md, protocols/failure-trace-review.md, companion/coupling/FINDINGS.md, experiments/cross-layer-coupling/README.md, editing/engineering-reliable-coding-agents.md]
---
A monograph and companion repo on reliability of coding agents as systems (measurement, grading, containment and recovery, retrieval and context, review, allocation and cost), with evidence-graded practice catalog, runnable protocols, skills, and several author-system measurements.

## Items

### 1. finding: On CodeScaleBench (370 paired tasks), a retrieval server raised Precision@10 from 0.095 to 0.313 and Recall@10 from 0.120 to 0.272, but end-to-end reward moved only +0.0349 (95% CI +0.0130 to +0.0579).
file: `editing/engineering-reliable-coding-agents.md`
> In my benchmark of enterprise-scale repository work, two instruments gave different accounts of the same retrieval tool. $\mathrm{Precision}@10$, the proportion of the first ten results judged relevant, rose from 0.095 to 0.313. **$\mathrm{Recall}@k$**, the fraction of judged necessary items found among the first $k$ results, rose at $k = 10$ from 0.120 to 0.272. The share of tasks for which at least one needed file appeared rose from 0.33 to 0.56.
file: `editing/engineering-reliable-coding-agents.md`
> The paired end-to-end reward across 370 tasks moved by only +0.0349, with a bootstrap 95 percent confidence interval of \[+0.0130, +0.0579\], $n = 370$.
file: `editing/engineering-reliable-coding-agents.md`
> That interval treated all 370 task-level differences as independent. The tasks came from 46 anchor repositories and were also grouped into 20 suites, but the resampling represented neither structure. The interval therefore likely understates uncertainty and should not be read as a valid bound on it.
limits: author-system measurement, not independent evidence; n = 370 tasks from 46 anchor repositories; bootstrap ignores repository and suite clustering so the interval likely understates uncertainty; workload is multi-repository work in large codebases.

### 2. finding: A lean-subagent treatment configured across four arms and about 200 trials produced zero subagent spawns; configuration is not behavior, so check that the mechanism under test actually executes before comparing outcomes.
file: `editing/engineering-reliable-coding-agents.md`
> In my repository-scale benchmark, I configured a lean-subagent treatment across four arms and roughly 200 trials, including investigation tasks, and observed zero subagent spawns. The result showed that the treatment never entered the causal path. It did not show that subagents were ineffective.
file: `editing/engineering-reliable-coding-agents.md`
> In my own enterprise-scale benchmark, one candidate task ran for 41 turns without a single call to the tool under test. By every static check we had, it was a perfect task, and for the tool comparison it was useless.
limits: author-system illustration; trial count "roughly 200"; does not show subagents are ineffective.

### 3. finding: An eleven-week replay of 1,286 work items over 22 execution pools: age-only FCFS gave 6.84 hours of priority-weighted flow time, plain priority and a four-feature weighted index both 6.70; a predeclared 15 percent promotion bar meant no elaborate policy shipped.
file: `editing/engineering-reliable-coding-agents.md`
> In an eleven-week replay of my fleet ledger, 1,286 work items crossed 22 execution pools. Age-only first-come scheduling produced 6.84 hours of priority-weighted flow time; a hybrid rule, plain priority, and a four-feature weighted index each produced 6.70 hours, within 0.1 percent of one another. I had fixed a 15 percent promotion requirement before the replay, so none of the more elaborate policies shipped.
limits: author-system replay of one fleet's recorded traffic; not a live deployment.

### 4. finding: A deterministic compaction fault fixture removed four load-bearing context records at one boundary and failed four of six layer gates (retrieval, recovery, grading, review), all traced to the single compaction event; catalog annotation found cross-layer edges for 116 of 206 practices (56.3%), 95.2% derived.
file: `companion/coupling/FINDINGS.md`
> The deterministic compaction reference fixture produced the predeclared signature. The control passed all six gates and the terminal task check. The treatment removed four named records at one boundary and failed Retrieval and context, Containment and recovery, Grading, and Review and accountability while Measurement and Allocation and cost remained observable. All four failed gate events point directly to the same compaction event in the trace.
file: `companion/coupling/FINDINGS.md`
> This is a harness result. The fixture was constructed to exercise the signature, invokes no model, and reports token and monetary cost as unavailable. It shows that the proposed trace can distinguish one common event with several outgoing paths from a forced retrieval-to-state-to-grading sequence. It does not show that a production compactor causes those failures or estimate their frequency.
file: `companion/coupling/FINDINGS.md`
> The complete provisional pass identifies at least one observed or derived cross-layer edge for 116 of 206 practices (56.3%). Ninety records have `none_observed` assessments. The 130 candidate edges contain 6 observed, 120 derived, and 4 hypothesized edges. The supported set therefore has 126 edges, and 95.2% of those are derived rather than directly observed.
limits: fixture invokes no model and was constructed to show the signature; says nothing about production compactor frequency; coupling annotations are provisional pending human adjudication.

### 5. finding: A null agent that only echoed each instruction got credit from some verifiers in an enterprise-scale benchmark, one giving full marks because its checker searched for vocabulary present in the prompt.
file: `editing/engineering-reliable-coding-agents.md`
> In my own audit of an enterprise-scale benchmark, I scored a null agent that merely repeated each instruction against every gradeable task. Some verifiers awarded the echo credit. One gave full marks because its checker searched for vocabulary that appeared in the prompt itself. An agent with no capability at all is a cheap adversary, and it found real defects.
limits: author-system audit; number of affected verifiers not stated; supplies no capability estimate.

### 6. idea: Move bulk tool output out of the active context into run-scoped artifacts behind a stable, costed pointer (command, status, size, fingerprint, location, completeness); the harness owns limits and failure behavior while the model chooses tail, search, range or full load.
file: `editing/engineering-reliable-coding-agents.md`
> The durable requirement is retrievable raw evidence behind a stable, costed pointer.
file: `editing/engineering-reliable-coding-agents.md`
> The model may choose among tail, search, range read, and full load within those limits. A failed write returns an explicit failure. The system must not claim that output was preserved when no artifact exists.
file: `editing/engineering-reliable-coding-agents.md`
> The evidence for file-backed tool output is limited to two directional practitioner accounts and no strong studies.

### 7. idea: Effective context length belongs to a model, configuration, workload and reliability threshold; qualify a model with context-size strata of the same tasks plus controlled additions, with repeated paired runs, rather than trust the advertised window.
file: `editing/engineering-reliable-coding-agents.md`
> **Effective context length** here means the largest assembled context at which a model still meets a specified reliability threshold on a defined workload. The value belongs to a model, configuration, workload, and engineering threshold.
file: `editing/engineering-reliable-coding-agents.md`
> Each stratum should contain the same task families and, when possible, the same underlying tasks with controlled additions to context. This separates the effect of context length from a change in task difficulty.

### 8. idea: Compare agent systems as paired runs on frozen tasks with a predeclared smallest effect worth acting on and repeat count sized from variance; adopt B only if the improvement clears the threshold, its interval does not cross no-change, and no safety or cost constraint fails.
file: `protocols/evaluation-comparison.md`
> B passes only if the estimated improvement clears the predeclared engineering
> threshold, its uncertainty does not cross the no-change boundary chosen for the
> decision, and no safety or cost constraint fails. Otherwise retain A or report
> the comparison as unresolved.
file: `protocols/evaluation-comparison.md`
> 3. Choose the number of repeats from the observed or pilot variance. If the
>    budget cannot detect the target effect, record that limitation before use.

### 9. idea: Failure attribution should be reproducible by a blinded reviewer from raw ordered events without post hoc narrative; if the trace cannot distinguish competing mechanisms, the trace schema or taxonomy fails, not the reviewer.
file: `protocols/failure-trace-review.md`
> 2. Give the reviewer the raw ordered events, revisions, tool inputs and outputs,
>    state transitions, and terminal artifact. Exclude post hoc narrative.
file: `protocols/failure-trace-review.md`
> The reviewer can cite the event that supports the attribution, distinguish it
> from downstream symptoms, and reproduce the label using the published taxonomy.
> If not, the trace or taxonomy fails the review.

### 10. instance: (unmeasured) A review gate reads its invariants and agent instructions from the base branch, so a proposed change cannot weaken the rules that judge it, and fails rather than run an empty ruleset.
file: `editing/engineering-reliable-coding-agents.md`
> In my background-agent review pipeline, the gate reads its invariant definitions and agent instructions from the base branch. The proposed change supplies neither. An author can modify the code under evaluation but cannot weaken the active rules within the same proposal. If the base branch lacks the required configuration, the check fails instead of running an empty ruleset that would accept everything.
