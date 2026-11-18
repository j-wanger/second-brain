---
name: "Move only mechanical decisions to a cheaper model"
kind: technique
attached_to:
  - {to: small-model-for-narrow-helpers, as: technique}
---
Move to a cheaper model only mechanical decisions, those deterministic, scriptable or cheaply checked afterwards. Keep judgment, such as review verdicts, on the strongest tier, since its failures are rare and pass/fail gates miss them.

## Sources
- sources/repos/obra__superpowers.md: a cost-cutting design requires every rung to list which decisions it moves to a cheaper model and show each is mechanical; rungs were pre-registered to die on quality regression
- sources/repos/parcadei__Continuous-Claude-v3.md: rules forbid the cheapest model for exploration that looks quick, since research needs cross-file tracing and a cheap model that misses connections wastes more time than it saves (unmeasured)

## History
- 2026-11-18 c: demoted from idea cheapen-mechanics-not-judgment: "Applied to cutting cost: move to a cheaper model only mechanical decisions" is the criterion for carrying out small-model-for-narrow-helpers's "Size models per role"; the per-role sizing choice is decided by the parent.
