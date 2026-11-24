---
repo: sjarmak__engineering-reliable-coding-agents
lens: coverage
---
## Items

### instance: The reliable-coding-agents catalog places each action on a six-rung autonomy ladder using reversibility, blast radius, signal quality and time sensitivity, while noting no cited study shows those placements reduce incidents (unmeasured)
file: `companion/LEARNINGS.md`
> Place each agent action on an explicit ladder from observe-only, inform, and recommend through act-with-approval, act-with-notification, and fully autonomous execution. Choose the rung by examining the action’s reversibility, blast radius, signal quality or confidence, and time sensitivity. This makes authority a property of a particular side effect rather than a permanent rating attached to an agent. Reversibility determines whether a mistaken action can be repaired, while blast radius determines how much of the system may require repair. Consequently, the same agent can restart an isolated worker at one rung and delete shared state only at another.
file: `companion/LEARNINGS.md`
> Bala Priya C’s directional practitioner article, [“When Should a DevOps Agent Act Without Human Approval?”](https://devops.com/when-should-a-devops-agent-act-without-human-approval/), supplies both the six-level ladder and the four scoring factors. No cited study establishes that using those placements reduces incidents. Time sensitivity deserves particular scrutiny because urgency can become a convenient justification for ceded control; the relevant question is whether a five-minute human delay would actually worsen the failure. Mitchell and colleagues ([2025](https://arxiv.org/abs/2502.02649)) contest the development of fully autonomous agents and argue that risk grows as control is ceded. Their position bounds the highest rung rather than validating the ladder. Use the framework to expose an autonomy decision for review, without converting qualitative judgments into a spurious numerical score.
decision: map/2 (condition): Adds factors beyond reversibility (signal quality, time sensitivity) that can move an action's control, and agrees with named levels over a weighted score.

### instance: The same catalog places human confirmation at measured failure points, entity disambiguation as well as irreversible mutation, and says fan-out races and double-spends need planner invariants because runtime approval cannot repair them (unmeasured)
file: `companion/LEARNINGS.md`
> Measure where the workflow confuses real-world entities and where it initiates irreversible mutations, then require human confirmation immediately before those transitions. At each checkpoint, present the evidence-linked reasoning chain and a summary of completed validation. Route the response to a component that records and applies the reviewer’s decision.
file: `companion/LEARNINGS.md`
> Placement based on workflow symmetry or intuition can impose review costs on routine steps or surface the decision after harm has occurred. Failure observations and state-transition boundaries should determine the gate location. Delegation fanout races and double-spends require planner invariants that make those states unreachable, since a runtime approval cannot reliably repair them. This entry covers checkpoint placement; typed action contracts and the broader escalation architecture require separate treatment.
decision: map/2 (condition): Consent also belongs at entity-confusion points, not only at irreversible actions, and some irreversible-class failures need invariants rather than consent.

### instance: The reliable-coding-agents catalog widens autonomy only through explicit transfer-of-control decisions backed by each action type's record of approval, correctness and human modification (unmeasured)
file: `companion/LEARNINGS.md`
> Measure approval, correctness, and human modification separately for each action type, then widen autonomy only through explicit transfer-of-control decisions supported by that record. Provide verification surfaces that make agent behavior understandable before granting greater freedom. Chapter 17 develops the graduated-autonomy model, including how evidence and review artifacts support each transition.
decision: map/1 (supports): Supports moving up a rung (toward delegate or standing loop) only on a measured per-work-type record, as the idea's promotion rule does.

### finding: A coding-agent reliability guide cites a Spotify engineering report: production rollbacks were caused by secondary-metric regressions that offline evaluation had missed. The guide calls this directional practitioner evidence; no counts are given
file: `companion/LEARNINGS.md`
> A reported vendor practice from Cursor ([2026](https://x.com/cursor_ai/status/2032148129038950779)) establishes that one provider paired offline benchmarks with online evaluation as public suites saturated, but supplies no methodology. Directional practitioner evidence from Spotify Engineering ([2026](https://engineering.atspotify.com/2026/5/better-experiments-with-llm-evals-a-funnel-not-a-fork)) describes evaluations as a verification funnel before experiments and reports production rollbacks caused by secondary-metric regressions that offline evaluation had missed. Spotify also advocates applying judges to A/B data to test whether judge-preferred variants agree with user outcomes.
limits: Secondhand: a synthesis citing a practitioner blog. There are no numbers, and the product is not an agent harness specifically.
decision: improving-the-harness/6 (supports): The Why says no stored finding shows a guard metric catching a regression. This is a reported case, though uncounted.

### instance: The same guide says pairing offline filtering with online experiments needs enough traffic, an experimentation platform and safeguards for exposed users. Short experiments may miss long-horizon effects, and judge calibration is local to product, population and period (unmeasured)
file: `companion/LEARNINGS.md`
> This pattern requires sufficient traffic, an experimentation platform, and safeguards for users exposed during measurement. Short experiments may miss long-horizon effects, rare harms, or changes that appear only after users adapt. Calibration is also local to a product, population, and period; agreement on one experiment does not establish durable judge validity or transfer it to another workload.
decision: improving-the-harness/6 (condition): Names when promotion on real-session numbers works: enough traffic and an experiment platform. It also says when the numbers mislead: windows too short, or a different population.

### instance: The guide warns that feedback-loop effects, such as in-context reward hacking, can grow with deployment scale, so a small pilot may under-detect them. Staged rollouts should keep representative feedback pathways. The basis is directional evidence from simulations (unmeasured)
file: `companion/LEARNINGS.md`
> In a simulated deployment study, Pan and colleagues ([2024](https://arxiv.org/abs/2402.06627)) found that feedback loops drove in-context reward hacking at test time. Static evaluation structurally omits this behavior because it fixes the input distribution and prevents outputs from changing later opportunities and incentives. The evidence is directional and comes from simulations, so it does not determine the size or form of the effect in a particular production system. It also supports an evaluation design rather than a runtime mitigation. Because loop effects can grow with deployment scale, a small pilot may under-detect them. Staged rollouts should retain representative feedback pathways and assess repeated behavior before broader safety certification.
decision: improving-the-harness/6 (condition): A shadow or small staged window can miss effects that appear only at scale or through feedback loops. Shadow mode, which never acts, cannot show them at all.

### instance: A coding-agent reliability guide advises testing deployed agents where each output can change later world state, retrieved context or engagement signals. A fixed dataset fixes the input distribution and so structurally omits feedback-loop behaviour (unmeasured)
file: `companion/LEARNINGS.md`
> Test deployed agents in repeated-interaction environments where each output can alter later world state, retrieved context, or engagement signals. Preserve the causal path from an action to the inputs that follow it instead of certifying behavior solely on a fixed dataset. Feedback can amplify side effects through output refinement, where generated material shapes subsequent material, and policy refinement, where the agent adapts to an environment it has already influenced.
decision: evaluation/10 (supports): Adds a third thing that pre-deployment evals miss, beside autonomy, oversight and perceived benefit: behaviour driven by feedback loops.
