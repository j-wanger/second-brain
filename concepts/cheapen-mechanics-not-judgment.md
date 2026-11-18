---
name: Move only mechanical decisions to a cheaper model
aliases: [cheapen mechanics never judgment]
kind: principle
parent: small-model-for-narrow-helpers
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: independent-verifier, type: supports, why: "a checker's verdict is judgment, so cutting its model tier raises how often it passes wrong work"}
---
Applied to cutting cost: move to a cheaper model only mechanical decisions, those deterministic, scriptable or cheaply checked afterwards. Keep judgment, such as review verdicts, on the strongest tier, since its failures are rare and pass/fail gates miss them.

## Implementations
- sources/repos/obra__superpowers.md: a cost-cutting design requires every rung to list which decisions it moves to a cheaper model and show each is mechanical; rungs were pre-registered to die on quality regression
- sources/repos/parcadei__Continuous-Claude-v3.md: rules forbid the cheapest model for exploration that looks quick, since research needs cross-file tracing and a cheap model that misses connections wastes more time than it saves (unmeasured)

## History
- 2026-11-18 b145: created from the superpowers repo study; child of small-model-for-narrow-helpers, adding the condition that decides which roles may move down
- 2026-11-18 b148: Implementations line from the Continuous-Claude-v3 repo study; statement unchanged
