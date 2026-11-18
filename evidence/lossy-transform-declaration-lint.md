---
name: Lint every agent read-path transform for how it reports data loss
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
A lint guard makes every export on a path an agent reads declare how it reports dropped, truncated or coerced data (report, marker, signal, none, or accepted silent), so a lossy transform cannot ship unclassified.

## Sources
- sources/repos/reticlehq__reticle.md: scripts/check-lossy-transforms.mjs, added after three silent-loss bugs, each found by hand, gave confident false negatives (unmeasured)

## History
- 2026-11-18 b152: created from the Reticle repo study
