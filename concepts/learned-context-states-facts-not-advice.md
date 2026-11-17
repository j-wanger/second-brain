---
name: Learned context holds facts about the environment, not advice
aliases: [environment facts only, no advice in learned context, hedges read as bans]
kind: principle
parent: null
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: skill-file-smells-persist, type: overlaps, why: "shared: advice written into agent-facing files misleads and stays; differs: this sets what learned context may admit at all"}
---
Admit to learned context only claims that can be judged against the environment, not advice on how a model should behave. Agents act on every sentence they read, hedges included: "do not assume X" reads as a ban on X.

## Implementations
- sources/repos/Infini-AI-Lab__hermit.md: the Hermit world-model learner admits only facts about the environment, never mentions host models, and stores each unknown quantity as its own hypothesis so a verdict on one leaves the others standing (unmeasured)
- sources/repos/Infini-AI-Lab__hermit.md: its briefing skill notes hosts execute every sentence, hedges included, and that a briefing tightened for its own sake loses routes, so material is evicted to the store instead (unmeasured)

## History
- 2026-11-17 b96: created from the Hermit repo; lint-out-done-advice held the technique, but no idea stated the admission rule
