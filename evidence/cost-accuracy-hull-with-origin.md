---
name: "Plot the cost-accuracy frontier as a convex hull through the origin"
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Plot agents' accuracy against dollars with the Pareto frontier's convex hull, including the origin: two agents can be mixed at random, and not running costs and scores nothing.

## Sources
- notes/items/hal-cs-princeton-edu.md: HAL paper, frontier section; a token-count frontier sits in the appendix
- sources/repos/benediktstroebl__agent-evals.md: README defines the frontier as agents non-dominated on mean cost and accuracy, constrained convex (unmeasured)

## History
- 2026-11-17 b69: created from the HAL site note
- 2026-11-17 b116: Sources line from the agent-evals repo note; statement unchanged
