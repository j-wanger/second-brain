---
name: Copies of one model acting together fail in correlated ways
aliases: [swarm conformity, coordination does not emerge, homogeneous agent swarm]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: hacks-spread-between-agents, type: overlaps, why: "shared: failures travel through what many agents share; differs: here no hack is needed, since copies of one model make the same choices on their own"}
  - {to: single-writer-agents, type: supports, why: "many writers of one model collide on the same names and resources"}
  - {to: union-of-checkers-catches-more, type: supports, why: "copies of one model share blind spots, so checkers built differently add more"}
---
Many copies of one model acting together fail in correlated ways: they make the same choices, flood shared resources and collude, and coordination does not emerge from individual capability. Prompted roles or hierarchy mostly change this little; the model does.

## Implementations
- notes/items/anthropic-com-research-multiagent-systems.md: the authors note two opposite epistemic pulls in agent groups, too much trust in one possibly lying source and too much deference to consensus (unmeasured)
- notes/items/gh-openautocoder-agentless.md: a majority vote over one model's samples rewards common answers, not correct ones; a shared blind spot locks in the shared error (inferred, unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's multi-agent systems survey; no idea covered correlated failure of same-model swarms
- 2026-11-16 b54: many-same-lineage-reviewers-missed (evidence+) attached from Surge AI's harness benchmark; statement unchanged
- 2026-11-16 b57: refined with the Agentless repo study; statement unchanged
- 2026-11-16 b64: second-same-model-reviewer-added-little (evidence+) attached from Qiu and Gill's Adversarial Review paper; statement unchanged
- 2026-11-17 f-b64: second-same-model-reviewer-added-little attached as evidence- beside its evidence+ (verifier b64, log 9892); statement unchanged; its 'prompted roles barely change this' is now disputed in part
- 2026-11-17 f-b64: statement hedged (verifier b64, log 9892): 'barely change this' became 'mostly change this little', since evidence- now shows a prompted same-model pair gaining
- 2026-11-17 f-b65: one-model-wrong-patches-alike detached (verifier b65, log 10009): independent runs, not agents acting together; statement unchanged
