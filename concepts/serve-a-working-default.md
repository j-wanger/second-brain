---
name: Give the acting agent a working default and keep the doubt in the store
aliases: [working default, do not export unresolved]
kind: pattern
parent: null
theme: context-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: abstain-when-unsupported, type: contrasts, why: "that one has the agent say what is missing; this one has the learner not pass its own doubt on when evidence favours one reading, since the actor then guesses"}
  - {to: grader-surfaces-uncertainty, type: contrasts, why: "a grader keeps an unclear label; a briefing for an agent that must act names the favoured reading as working"}
---
When learned knowledge leaves a reading unresolved, keep the doubt and the alternatives in the store, but give the acting agent the reading the evidence favours, labelled as working. Passing it on as unresolved makes the agent guess.

## Implementations
- sources/repos/Infini-AI-Lab__hermit.md: the Hermit world-model learner ships every rule a host must act on with a working default, while the memory entry keeps what is still open (unmeasured)

## History
- 2026-11-17 b96: created from the Hermit repo; no idea covered how a learner's uncertainty should reach the agent that acts
