---
name: With deferred tool loading, near-duplicate tools were almost never chosen right
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence-}
  - {to: tool-interface-is-context, as: evidence+}
---
Under deferred tool loading, near-duplicate tools were chosen right 1/40, since descriptions are not seen at selection; flat loading got 56/56 at +9k-22k tokens per call, so the distinction must sit in the name.

## Sources
- sources/repos/intel__dokimi.md: research records X022 and F015; local run, setup sparsely described

## History
- 2026-11-17 b132: created from the dokimi repository
