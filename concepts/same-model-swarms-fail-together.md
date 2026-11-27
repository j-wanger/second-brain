---
name: Shared models, prompts or context can make agents fail together
aliases: [swarm conformity, coordination does not emerge, homogeneous agent swarm]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: missing-information, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: hacks-spread-between-agents, type: overlaps, why: "shared: failures travel through what many agents share; differs: here no hack is needed, since copies of one model make the same choices on their own"}
  - {to: single-writer-agents, type: supports, why: "many writers of one model collide on the same names and resources"}
  - {to: union-of-checkers-catches-more, type: supports, why: "copies of one model share blind spots, so checkers built differently can add more, though difference alone does not guarantee independence"}
  - {to: mix-models-only-of-comparable-quality, type: contrasts, why: "shared: one model or several in a multi-model component; differs: this one warns against copies of one model, that one judges a model mix as a combination"}
  - {to: failures-correlate-across-models, type: overlaps, why: "shared: agent failures are correlated, not independent; differs: here copies of one model act together, there distinct models fail the same tasks on their own"}
---
Agents sharing a model, prompts, context or tests can fail in correlated ways: the same choices, shared-resource floods, collusion. Agreement is not independent evidence by itself, and different models or role prompts do not guarantee independence.

## Implementations
- notes/items/anthropic-com-research-multiagent-systems.md: the authors note two opposite epistemic pulls in agent groups, too much trust in one possibly lying source and too much deference to consensus (unmeasured)
- notes/items/gh-openautocoder-agentless.md: a majority vote over one model's samples rewards common answers, not correct ones; a shared blind spot locks in the shared error (inferred, unmeasured)
- notes/items/arxiv-org-abs-2606-05391.md: developers count two agents agreeing as extra confidence; same-lineage models share blind spots, so agreement is not verification (the note's reasoning, unmeasured)
- notes/items/arxiv-org-abs-2608-21311.md: a same-family builder-reviewer warning keys on model family, not product or runtime, since one product can run several models (rests on cited self-preference work, unmeasured)
- sources/repos/kirodotdev__KiroCrew.md: a design essay holds that an agent hierarchy must rest on asymmetric permission, context or verifier; agent B as agent A with another prompt buys only latency (unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's multi-agent systems survey; no idea covered correlated failure of same-model swarms
- 2026-11-16 b54: many-same-lineage-reviewers-missed (evidence+) attached from Surge AI's harness benchmark; statement unchanged
- 2026-11-16 b57: refined with the Agentless repo study; statement unchanged
- 2026-11-16 b64: second-same-model-reviewer-added-little (evidence+) attached from Qiu and Gill's Adversarial Review paper; statement unchanged
- 2026-11-17 f-b64: second-same-model-reviewer-added-little attached as evidence- beside its evidence+ (verifier b64, log 9892); statement unchanged; its 'prompted roles barely change this' is now disputed in part
- 2026-11-17 f-b64: statement hedged (verifier b64, log 9892): 'barely change this' became 'mostly change this little', since evidence- now shows a prompted same-model pair gaining
- 2026-11-17 f-b65: one-model-wrong-patches-alike detached (verifier b65, log 10009): independent runs, not agents acting together; statement unchanged
- 2026-11-17 b84: refined with the human oversight interview study; statement unchanged
- 2026-11-17 b84: refined with the AI-to-AI code review study; statement unchanged
- 2026-11-17 b113: overlaps relation to the new idea failures-correlate-across-models; statement unchanged
- 2026-11-18 b135: refined with the KiroCrew repo study; statement unchanged
- 2026-11-18 b150: refined with the Proteus repo study; statement unchanged
- 2026-11-18 f-b150: verifier b150 (log 20012): a self-maintained role file plus a shared roster is role specialization, which b150's store_gap said no idea covers; the line also added 'not emergence', which the source does not say; it now sits on the new idea shared-roster-lets-agents-pick-roles; proteus-evolve__Proteus line removed; statement unchanged
- 2026-11-24 b187: contrasts relation to the new idea mix-models-only-of-comparable-quality; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/7 (sources/owner/2026-11-26-walkthrough-harness-engineering-7-delegation-and-writing.md); reviewer-accepted wording (review/harness-engineering-7-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to union-of-checkers-catches-more); relation why (to mix-models-only-of-comparable-quality)
