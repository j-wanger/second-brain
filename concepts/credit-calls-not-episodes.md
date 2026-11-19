---
name: Credit individual calls, not only whole episodes
aliases: [step-level credit assignment, call-level reward]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: ablation-ladder, type: borrows_from, why: "comparing a call against skipping it from the same state is an ablation of one step"}
---
An episode's success reward cannot tell a call that helped from one the run survived, so it cannot teach when to call a skill. Credit each call with a step-level signal, such as call against skip from one state.

## Implementations
- sources/repos/ChenChiShui__selective-skill-invocation.md: a successful run rewarded +1 despite clearly harmful heat_object calls motivates step-level preference pairs

## History
- 2026-11-17 b90: created from the Skill or Skip repo; no idea covered call-level credit assignment in agent training
- 2026-11-17 b95: weekly-credit-taught-inaction (evidence-) attached from the Reef repo study; statement unchanged
