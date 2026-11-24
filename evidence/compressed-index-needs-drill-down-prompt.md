---
name: "A compressed skill index collapsed without a drill-down instruction"
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence-}
---
Without the routing prompt's instruction to return the most specific sub-skill, every compressed skill-index variant collapsed to about 30-60% on training: the model picked the area lead instead of drilling into the list.

## Sources
- sources/repos/garrytan__gbrain.md: evals/functional-area-resolver/README.md; an earlier run with synthetic variants; approximate range only

## History
- 2026-11-23 b177: created from gbrain note item 42 (measurement lens)
