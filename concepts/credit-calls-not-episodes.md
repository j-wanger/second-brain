---
name: "Credit individual calls where attribution matters"
aliases: [step-level credit assignment, call-level reward]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: ablation-ladder, type: borrows_from, why: "comparing a call against skipping it from the same state is an ablation of one step"}
---
An episode's success reward cannot tell a call that helped from one the run survived. Where that attribution matters, step-level evidence such as call against skip from one state can help, if its state, alternatives and horizon fit.

## Implementations
- sources/repos/ChenChiShui__selective-skill-invocation.md: a successful run rewarded +1 despite clearly harmful heat_object calls motivates step-level preference pairs

## History
- 2026-11-17 b90: created from the Skill or Skip repo; no idea covered call-level credit assignment in agent training
- 2026-11-17 b95: weekly-credit-taught-inaction (evidence-) attached from the Reef repo study; statement unchanged
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
