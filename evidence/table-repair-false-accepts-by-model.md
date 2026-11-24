---
name: "On held-out table repairs, one mid-tier model exceeded the false-accept bar"
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: mixed}
---
Repairing malformed memory tables on a held-out set, two models passed the gate 95/99 with 0/99 false accepts, while a mid-tier model passed 96/99 but with 3/99 (3.0%) false accepts, failing a preregistered 1% bar.

## Sources
- sources/repos/garrytan__gbrain.md: evals/fence-repair-tier3/README.md; three runs per model; hand-written synthetic cases; 33 held-out fences reach the model; the bar applies to both sets and the held-out set decides; claude-opus-4-7 also missed it on the round 1 set (3/165)

## History
- 2026-11-23 b177: created from gbrain note item 44 (measurement lens)
- 2026-11-23 f-b177: renamed to the held-out set (verifier b177, log 23128): a second model also missed the bar on the round 1 set, so "alone" overstated; Sources line notes it
