---
name: Per-step accuracy fell later in a run, and errors stuck
kind: finding
attached_to:
  - {to: success-decays-with-horizon, as: evidence+}
  - {to: own-unchecked-output-compounds, as: evidence+}
---
With no per-step correctness feedback, per-step accuracy was 0.58 in the first third of a trajectory and 0.44 in the last third, and errors rarely recovered.

## Sources
- notes/items/arxiv-org-abs-2609-01660.md: synthetic exact-oracle tasks; no feedback arm was run, so the effect of step checks is untested

## History
- 2026-11-17 b77: created from the long-horizon degradation paper
