---
name: Spend inference compute by what earns its cost
aliases: [compute-optimal test-time scaling, adaptive inference strategy]
kind: tradeoff
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: small-model-for-narrow-helpers, type: overlaps, why: "shared: spend model capacity where the job needs it; differs: this one picks how extra inference compute is spent, that one the model size per role"}
  - {to: "cost-beside-accuracy", type: "supports", why: "a strategy's cost is reported beside its accuracy; matched compute is one way to test efficiency"}
  - {to: spend-before-the-run, type: overlaps, why: "shared: how a fixed budget is spent moves the result; differs: that idea is about choosing continuation, reset or restart from evidence, this one about how extra inference compute is spent"}
  - {to: coverage-then-selection, type: overlaps, why: "shared: how extra inference compute pays; differs: this one picks the compute method by what earns its cost, that one splits any sampling gain into coverage and selection"}
---
The best way to spend extra inference compute (parallel samples, verifier search, sequential revision) can depend on how hard the task is for that model. Use a fixed method or per-task choice by which earns its cost on representative work.

## Implementations
- notes/items/arxiv-org-abs-2408-03314.md: Snell et al. bin MATH questions by the base model's own pass rate and pick beam search, best-of-N or revision per bin, with the pick cross-validated
- notes/items/arxiv-org-abs-2607-19338.md: CodeRescue chooses per failure among repair from the error, a different-approach restart and escalation to a stronger model, rather than always escalating (paper withdrawn)
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: a planner model picks the implementation model and escalates to a stronger one when the agent struggles (unmeasured)
- notes/items/arxiv-org-abs-2604-07494.md: Triage proposes routing each software task to a model tier by a precomputed code-health score, the worst touched file deciding, erring toward the expensive tier (proposal, no results)
- notes/items/gh-aaif-goose-goose.md: goose's lead/worker cascade let a strong model plan the first turns, a cheaper one execute, and the strong one return after repeated failures; it was removed about eight months later with no stated reason or measured win
- notes/items/arxiv-org-abs-2606-22902.md: the authors frame routers as failing from missing information, not weak reasoning, and feed the deciding model per-dimension pass rates from a probing set, information beyond the task text for choosing per task (framing claim)
- sources/repos/BerriAI__litellm.md: adaptive router Thompson-samples a Beta posterior per request type and model from regex-detected conversation signals; the authors call the update mapping an unvalidated v0 guess

## History
- 2026-11-16 b16: created from Snell et al. on test-time compute; no idea covered choosing a compute strategy per task
- 2026-11-16 b18: strong-plans-cheap-implements and cheap-model-until-stall (technique) attached from FrugalEvo; statement unchanged
- 2026-11-16 b43: evidence attached from CR-Bench-v2; statement unchanged
- 2026-11-16 f-b43: 2611-02566 line removed (verifier b43, log 6243): a fixed second pass on every review is not choosing compute per task, and the result is already the finding second-review-pass-gain-shrank-on-strong-model; statement unchanged
- 2026-11-16 b51: small-model-helper-enough (evidence+) attached from SWE-Edit; statement unchanged
- 2026-11-16 b51: refined with CodeRescue; four findings and two techniques attached; statement unchanged
- 2026-11-16 b52: refined with the Cockroach Labs pipeline post; statement unchanged
- 2026-11-16 b52: evidence attached from Cognition's multi-agents-working post; statement unchanged
- 2026-11-16 b55: overlaps relation added to coverage-then-selection (new, S*)
- 2026-11-16 f-b51: small-model-helper-enough dropped (verifier b51, log 7687): a bigger helper model adding little does not vary compute by task difficulty; statement unchanged
- 2026-11-16 f-fix-b55: overlaps relation added to the new small-model-for-narrow-helpers (verifier fix-b55, log 8953); statement unchanged
- 2026-11-16 b67: refined with Triage; statement unchanged
- 2026-11-17 f-fix-b63: search-strategies-no-difference-mle attached as evidence- (verifier fix-b63, log 10365): the choice of search method made no significant difference; statement unchanged
- 2026-11-17 b72: small-siblings-cover-large-model-solves (evidence+) attached from the code-model cascade paper; statement unchanged
- 2026-11-17 b74: small-model-learned-when-to-ask (evidence+) and ask-expert-tool (technique) attached from SWE-Protege; statement unchanged
- 2026-11-17 b75: child route-on-early-turn-evidence created from SWE-Router; statement unchanged
- 2026-11-17 b75: refined with goose; statement unchanged
- 2026-11-17 b79: fix-structure-predicted-task-success (evidence+) attached from the issue-resolution difficulty paper; statement unchanged
- 2026-11-17 b81: regret-against-per-task-oracle (technique) and router-beat-fixed-model-in-distribution (evidence+) attached from the Agent-as-a-Router paper; statement unchanged
- 2026-11-17 b83: max-effort-no-gain-over-xhigh (evidence+) attached from the Artificial Analysis index; statement unchanged
- 2026-11-17 f-b81: refined with Agent-as-a-Router (verifier b81, log 12301); router-gained-from-past-pass-rates (evidence+) and single-strong-model-beat-router (evidence-) moved here from route-on-early-turn-evidence (logs 12302, 12305); statement unchanged
- 2026-11-17 b89: Implementations line from the litellm repo note
- 2026-11-17 f-b97: laddering-matched-top-effort-cheaper (evidence+) attached (verifier b97, log 14135); statement unchanged
- 2026-11-17 f-b102: refined with the agent-budget-control router, moved from retry-only-on-the-cause (verifier b102, log 14720); signed-off statement unchanged
- 2026-11-17 f-b102: agent-budget-control router line not kept (verifier b102, log 14720): the same project's router is already held here as the CodeRescue paper line, the finding recovery-router-beat-fixed-policies (with a Sources line from this repository) and the technique lambda-cost-knob; one design counted once, and the 8th counted line would exceed the body cap; signed-off statement unchanged
- 2026-11-17 b109: least-effort-classifier (technique) attached from the goose repo study; statement unchanged
- 2026-11-17 f-fix-b103: correction to the f-b102 'refined with the agent-budget-control router' line above (verifier fix-b103, log 15293): no Implementations line was added; the router is held by the CodeRescue line, recovery-router-beat-fixed-policies and lambda-cost-knob
- 2026-11-18 f-b139: per-category-bandit-regret-in-simulation (evidence+) attached, split from router-stats-cut-regret-on-mock-models (verifier b139, log 19069); statement unchanged
- 2026-11-18 c: route-on-early-turn-evidence demoted to technique route-on-early-turn-evidence, attached here ("Applied to choosing a cheap or strong model ... the cheap model's first turns ... can" show difficulty is a specific way to carry out match-compute-to-difficulty's "estimate difficulty and choose per task".)
- 2026-11-18 c: thinking-can-eat-the-reply-cap demoted to technique thinking-can-eat-the-reply-cap, attached here ("For short structured calls, turn thinking off" is a narrower setting of match-compute-to-difficulty's choice of how much inference compute a call gets ("one fixed method wastes budget ... choose per task"), with a failure (empty reply) as its reason.)
- 2026-11-16 p: owner accepted proposal match-compute-to-difficulty@b112; statement replaced
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to small-model-for-narrow-helpers); relation why (to spend-before-the-run); relation why (to coverage-then-selection)
- 2026-11-26 p: owner accepted proposal match-compute-to-difficulty@he-walkthrough-2026-11-26; statement replaced
- 2026-11-26 harness-engineering closeout: name replaced with the reviewer-accepted display name (review/harness-engineering-6-idea-rewordings-2026-11-26.md) after the signed rewording was accepted and pulled (33b07141)
- 2026-11-27 evaluation closeout: relation why (to cost-beside-accuracy) revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
