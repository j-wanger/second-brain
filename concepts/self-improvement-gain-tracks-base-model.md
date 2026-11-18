---
name: A self-improvement loop's gain depends on the base model
aliases: [gain grows with base model size, base capability sets the gain]
kind: principle
parent: null
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: scaffold-self-improvement-varies-by-task, type: overlaps, why: "shared: one loop's gain is not a single number; differs: that one varies by task type, this one by base model"}
status: dropped
demoted_to: self-improvement-gain-tracks-base-model
---
The same self-improvement loop can gain more on a larger base model and little on a weaker model family, so a gain shown on one base model says little about another.

## Implementations
- sources/repos/LeapLabTHU__Absolute-Zero-Reasoner.md: source of the self-play-gain-grew-with-model-size finding (evidence+); no separate instance

## History
- 2026-11-17 f-b98: created (verifier b98, log 14196): every arm of the self-play finding had the executor, so it bears on base-model dependence, not on whether an outside check is needed; no idea stated base-model dependence
- 2026-11-17 b129: regularized-search-gains-on-flash (evidence-) attached from the RRSI repo study; statement unchanged, since it says only that a larger model can gain more
- 2026-11-18 b141: weaker-target-gained-more-nightly attached as evidence- and evidence+: the weaker target gained more, tracking headroom, and the gain still differed by model from the SkillOpt repo study; statement unchanged
- 2026-11-18 c: demoted to finding self-improvement-gain-tracks-base-model on select-changes-with-the-deployed-agent: 'the same self-improvement loop can gain more on a larger base model' is one measured self-play result (Absolute-Zero) that supports 'a change's value ... belongs to the agent that will run it: model, prompt ...'; its only Implementations line points to that finding.
