---
name: Keep evaluation data out of what the agent learns or sees
aliases: [no online learning on the test stream, learn on training then freeze, no leakage into context]
kind: principle
state: proposed
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "keeping learned memory and prepared context from contaminating scores", conditions: null, evidence: "design argument in AWM, DC and sleep-time notes; not measured", cost: "lose test-time gains"}
  - {hub: na-na, edge: applies_to, part: "curate lessons on the training split only; freeze for promotion and audit; digest writer sees exactly what the test designer sees", conditions: null, evidence: "split discipline", cost: null}
relations:
  - {to: induce-routines-from-successes, type: supports, why: "bounds where lessons may be learned"}
  - {to: precompute-before-the-question, type: supports, why: "bounds what the offline pass may see"}
---
Memory an agent learns must be built on training items and frozen before scoring, and any helper that prepares its context must see no more than the agent may. Otherwise test information leaks in.

## Implementations
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet learns online over the test set in order (the case to avoid)
- notes/items/arxiv-org-abs-2409-07429.md: AWM online induction mixes training and evaluation (the case to avoid)
- notes/items/arxiv-org-abs-2504-13171.md: sleep-time digest writer must not see code or graded mutants, and its examples must come from training bugs only

## History
- 2026-11-15 b1: created from Dynamic Cheatsheet, with AWM as a second instance
- 2026-11-15 b1: refined with sleep-time compute; widened from "when memory is learned" to "what any context-preparing helper may see", since both are the same leak of test data into context
