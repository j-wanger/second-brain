---
name: With no precedent, agents fell back to the same defaults
status: dropped
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
With all existing endpoints removed, four agents from two providers chose the same implementation defaults in 359 of 360 runs.

## Sources
- notes/items/arxiv-org-abs-2610-38244.md: Stage 1

## History
- 2026-11-16 b52: created from the precedent-or-intent paper
- 2026-11-16 f-b52: dropped (verifier b52, log 7860): with every endpoint removed there was nothing in the workspace to build on, so it is not evidence+ for build-on-what-the-workspace-holds; no idea covers agents sharing implementation defaults (store_gap)
