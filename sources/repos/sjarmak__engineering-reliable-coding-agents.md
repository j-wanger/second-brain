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

### 11. instance: The reliable-coding-agents catalog places each action on a six-rung autonomy ladder using reversibility, blast radius, signal quality and time sensitivity, while noting no cited study shows those placements reduce incidents (unmeasured)
file: `companion/LEARNINGS.md`
> Place each agent action on an explicit ladder from observe-only, inform, and recommend through act-with-approval, act-with-notification, and fully autonomous execution. Choose the rung by examining the action’s reversibility, blast radius, signal quality or confidence, and time sensitivity. This makes authority a property of a particular side effect rather than a permanent rating attached to an agent. Reversibility determines whether a mistaken action can be repaired, while blast radius determines how much of the system may require repair. Consequently, the same agent can restart an isolated worker at one rung and delete shared state only at another.
file: `companion/LEARNINGS.md`
> Bala Priya C’s directional practitioner article, [“When Should a DevOps Agent Act Without Human Approval?”](https://devops.com/when-should-a-devops-agent-act-without-human-approval/), supplies both the six-level ladder and the four scoring factors. No cited study establishes that using those placements reduces incidents. Time sensitivity deserves particular scrutiny because urgency can become a convenient justification for ceded control; the relevant question is whether a five-minute human delay would actually worsen the failure. Mitchell and colleagues ([2025](https://arxiv.org/abs/2502.02649)) contest the development of fully autonomous agents and argue that risk grows as control is ceded. Their position bounds the highest rung rather than validating the ladder. Use the framework to expose an autonomy decision for review, without converting qualitative judgments into a spurious numerical score.
decision: map/2 (condition): Adds factors beyond reversibility (signal quality, time sensitivity) that can move an action's control, and agrees with named levels over a weighted score.

### 12. instance: The same catalog places human confirmation at measured failure points, entity disambiguation as well as irreversible mutation, and says fan-out races and double-spends need planner invariants because runtime approval cannot repair them (unmeasured)
file: `companion/LEARNINGS.md`
> Measure where the workflow confuses real-world entities and where it initiates irreversible mutations, then require human confirmation immediately before those transitions. At each checkpoint, present the evidence-linked reasoning chain and a summary of completed validation. Route the response to a component that records and applies the reviewer’s decision.
file: `companion/LEARNINGS.md`
> Placement based on workflow symmetry or intuition can impose review costs on routine steps or surface the decision after harm has occurred. Failure observations and state-transition boundaries should determine the gate location. Delegation fanout races and double-spends require planner invariants that make those states unreachable, since a runtime approval cannot reliably repair them. This entry covers checkpoint placement; typed action contracts and the broader escalation architecture require separate treatment.
decision: map/2 (condition): Consent also belongs at entity-confusion points, not only at irreversible actions, and some irreversible-class failures need invariants rather than consent.

### 13. instance: The reliable-coding-agents catalog widens autonomy only through explicit transfer-of-control decisions backed by each action type's record of approval, correctness and human modification (unmeasured)
file: `companion/LEARNINGS.md`
> Measure approval, correctness, and human modification separately for each action type, then widen autonomy only through explicit transfer-of-control decisions supported by that record. Provide verification surfaces that make agent behavior understandable before granting greater freedom. Chapter 17 develops the graduated-autonomy model, including how evidence and review artifacts support each transition.
decision: map/1 (supports): Supports moving up a rung (toward delegate or standing loop) only on a measured per-work-type record, as the idea's promotion rule does.

### 14. finding: A coding-agent reliability guide cites a Spotify engineering report: production rollbacks were caused by secondary-metric regressions that offline evaluation had missed. The guide calls this directional practitioner evidence; no counts are given
file: `companion/LEARNINGS.md`
> A reported vendor practice from Cursor ([2026](https://x.com/cursor_ai/status/2032148129038950779)) establishes that one provider paired offline benchmarks with online evaluation as public suites saturated, but supplies no methodology. Directional practitioner evidence from Spotify Engineering ([2026](https://engineering.atspotify.com/2026/5/better-experiments-with-llm-evals-a-funnel-not-a-fork)) describes evaluations as a verification funnel before experiments and reports production rollbacks caused by secondary-metric regressions that offline evaluation had missed. Spotify also advocates applying judges to A/B data to test whether judge-preferred variants agree with user outcomes.
limits: Secondhand: a synthesis citing a practitioner blog. There are no numbers, and the product is not an agent harness specifically.
decision: improving-the-harness/6 (supports): The Why says no stored finding shows a guard metric catching a regression. This is a reported case, though uncounted.

### 15. instance: The same guide says pairing offline filtering with online experiments needs enough traffic, an experimentation platform and safeguards for exposed users. Short experiments may miss long-horizon effects, and judge calibration is local to product, population and period (unmeasured)
file: `companion/LEARNINGS.md`
> This pattern requires sufficient traffic, an experimentation platform, and safeguards for users exposed during measurement. Short experiments may miss long-horizon effects, rare harms, or changes that appear only after users adapt. Calibration is also local to a product, population, and period; agreement on one experiment does not establish durable judge validity or transfer it to another workload.
decision: improving-the-harness/6 (condition): Names when promotion on real-session numbers works: enough traffic and an experiment platform. It also says when the numbers mislead: windows too short, or a different population.

### 16. instance: The guide warns that feedback-loop effects, such as in-context reward hacking, can grow with deployment scale, so a small pilot may under-detect them. Staged rollouts should keep representative feedback pathways. The basis is directional evidence from simulations (unmeasured)
file: `companion/LEARNINGS.md`
> In a simulated deployment study, Pan and colleagues ([2024](https://arxiv.org/abs/2402.06627)) found that feedback loops drove in-context reward hacking at test time. Static evaluation structurally omits this behavior because it fixes the input distribution and prevents outputs from changing later opportunities and incentives. The evidence is directional and comes from simulations, so it does not determine the size or form of the effect in a particular production system. It also supports an evaluation design rather than a runtime mitigation. Because loop effects can grow with deployment scale, a small pilot may under-detect them. Staged rollouts should retain representative feedback pathways and assess repeated behavior before broader safety certification.
decision: improving-the-harness/6 (condition): A shadow or small staged window can miss effects that appear only at scale or through feedback loops. Shadow mode, which never acts, cannot show them at all.

### 17. instance: A coding-agent reliability guide advises testing deployed agents where each output can change later world state, retrieved context or engagement signals. A fixed dataset fixes the input distribution and so structurally omits feedback-loop behaviour (unmeasured)
file: `companion/LEARNINGS.md`
> Test deployed agents in repeated-interaction environments where each output can alter later world state, retrieved context, or engagement signals. Preserve the causal path from an action to the inputs that follow it instead of certifying behavior solely on a fixed dataset. Feedback can amplify side effects through output refinement, where generated material shapes subsequent material, and policy refinement, where the agent adapts to an environment it has already influenced.
decision: evaluation/10 (supports): Adds a third thing that pre-deployment evals miss, beside autonomy, oversight and perceived benefit: behaviour driven by feedback loops.
