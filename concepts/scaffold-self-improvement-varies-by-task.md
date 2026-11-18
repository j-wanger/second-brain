---
name: Scaffold self-improvement gains on some task types and not others
aliases: []
kind: principle
parent: null
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: improve-scaffold-before-weights, type: bounds, why: "scaffold edits are the cheap lever that idea names; this records task types where that lever gave little"}
status: dropped
demoted_to: scaffold-self-improvement-varies-by-task
---
A loop that edits only an agent's scaffold can gain on multi-step coding tasks yet give little on reasoning benchmarks, where the whole system may score below its base model used alone.

## Implementations
- notes/items/arxiv-org-abs-2504-15228.md: SICA's agent edits its own Python scaffold over 15 iterations with no weight updates and is scored on coding and reasoning benchmarks alike
- sources/repos/THU-Agent__continual-harness-evolution.md: Meta-Harness onboarding says search fits long-horizon repeated tasks with a fixed model and a stable evaluation loop, and fits poorly when the gain must come from the model (unmeasured)

## History
- 2026-11-17 f-b67: created (verifier b67, log 10432): b67's store_gap said no idea covers harness self-improvement helping only on some task types, which makes the outcome new; self-improving-agent-below-base-on-reasoning moved here from cost-beside-accuracy
- 2026-11-17 b95: harness-only-evolution-frozen-small-model (evidence+) attached from the dsh-harness-evolution repo study; statement unchanged
- 2026-11-17 f-b95: verifier b95 (log 13956): harness-only-evolution-frozen-small-model detached; restated, it shows heavy gains on every agent benchmark and tests no reasoning benchmark
- 2026-11-17 b106: refined with the continual-harness-evolution repo; statement unchanged
- 2026-11-18 c: demoted to finding scaffold-self-improvement-varies-by-task on improve-scaffold-before-weights: A measured result ("gain on multi-step coding tasks yet give little on reasoning benchmarks") that limits the scaffold lever improve-scaffold-before-weights prefers; it decides no choice itself.
