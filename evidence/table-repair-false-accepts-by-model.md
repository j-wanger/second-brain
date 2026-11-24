---
name: "On one narrow repair job, a mid-tier model alone missed the false-accept bar"
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: mixed}
---
Repairing malformed memory tables on a held-out set, two models passed the gate 95/99 with 0/99 false accepts, while a mid-tier model passed 96/99 but with 3/99 (3.0%) false accepts, failing a preregistered 1% bar.

## Sources
- sources/repos/garrytan__gbrain.md: evals/fence-repair-tier3/README.md; three runs per model; hand-written synthetic cases; 33 held-out fences reach the model

## History
- 2026-11-23 b177: created from gbrain note item 44 (measurement lens)
