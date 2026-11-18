---
name: Check the transcript for failure modes inline every few turns
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Every third turn, ask a classifier one yes/no question per failure mode on the transcript, inline; a mode over its calibrated threshold appends one corrective note to the context. The check delays the next step, up to a 5-second timeout.

## Sources
- sources/repos/dbreunig__pi-mast-steer.md: README and src/index.ts; five MAST failure modes; never before the second turn (unmeasured)

## History
- 2026-11-17 f-b121: created from the pi-mast-steer repo Sources line on async-observer-injects-guidance (verifier b121, log 16915): the repo's check runs inline, not as an asynchronous call that never blocks the loop
