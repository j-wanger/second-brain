---
name: Whether an available skill fired depended on the task's shape
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
Across 40+ runs with candidates pasted inline, a listed skill was never invoked. In a cold run it fired 2/3 on a conversational ask with code on disk, 3/3 on its description's trigger language, and 0/3 inline.

## Sources
- sources/repos/trailofbits__skills.md: plugins/variant-analysis/evals/README.md; Opus 5; baselines already scored 1.00, so the delta was saturated; the trigger table comes from one cold run of 9 runs

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
