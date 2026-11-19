---
name: Learned context holds facts about the environment, not advice
aliases: [environment facts only, no advice in learned context, hedges read as bans]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
---
Admit to learned context only claims that can be judged against the environment, not advice on how a model should behave. Agents act on every sentence they read, hedges included: "do not assume X" reads as a ban on X.

## Implementations
- sources/repos/Infini-AI-Lab__hermit.md: the Hermit world-model learner admits only facts about the environment and never mentions host models (unmeasured)
- sources/repos/Infini-AI-Lab__hermit.md: its briefing skill notes hosts execute every sentence, hedges included (unmeasured)
- sources/repos/akitaonrails__ai-memory.md: a catch-me-up digest prompt forbids padding an empty snapshot with generic advice; it says no activity is recorded yet (unmeasured)

## History
- 2026-11-17 b96: created from the Hermit repo; lint-out-done-advice held the technique, but no idea stated the admission rule
- 2026-11-17 f-b96: verifier b96 (log 14041 and missed items): the one-hypothesis-per-quantity clause moved to the new idea one-hypothesis-per-quantity, and the compression-bias half moved to append-only-memory; neither illustrates this idea; statement unchanged
- 2026-11-17 b111: refined with the ai-memory repo study; statement unchanged
- 2026-11-18 c: skill-file-smells-persist demoted to finding skill-file-smells-persist, attached here (An observed result (smells are "common" and "later revisions almost never remove them") supporting learned-context-states-facts-not-advice, which bars "advice on how a model should behave" from agent-read files.)
