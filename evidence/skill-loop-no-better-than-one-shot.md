---
name: An iterative skill-optimization loop tied a one-shot rewrite at higher cost
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
For automatic skill optimization, an iterative reflect loop and a single gated rewrite both scored 0.54 on held-out tasks (p = 1.00) while the loop cost about 1.8x as much; every edit the loop kept came at its first step.

## Sources
- sources/repos/garrytan__gbrain.md: docs/guides/skillopt.md; one re-baseline in a separate eval repo

## History
- 2026-11-17 b126: created from the gbrain repo study
