---
name: With no precedent, agents fell back to the same defaults
kind: finding
attached_to:
  - {to: agents-fall-back-on-shared-defaults, as: evidence+}
---
With all existing endpoints removed, four agents from two providers chose the same implementation defaults in 359 of 360 runs.

## Sources
- notes/items/arxiv-org-abs-2610-38244.md: Stage 1

## History
- 2026-11-16 b52: created from the precedent-or-intent paper
- 2026-11-16 f-b52: dropped (verifier b52, log 7860): with every endpoint removed there was nothing in the workspace to build on, so it is not evidence+ for build-on-what-the-workspace-holds; no idea covers agents sharing implementation defaults (store_gap)
- 2026-11-16 f-fix-b55: restored and attached to the new agents-fall-back-on-shared-defaults (verifier fix-b55, log 8972): a drop with a 'no idea covers' store_gap should have been new
