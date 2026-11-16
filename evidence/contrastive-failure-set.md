---
name: Learn only from runs the edited part made fail
kind: technique
attached_to:
  - {to: reflect-only-on-fixable-failures, as: technique}
---
Run each training task with and without the component being tuned; keep tasks that succeeded without it and failed with it, and have an analyzer diff the two trajectories to say what the component lost.

## Sources
- notes/items/arxiv-org-abs-2510-00615.md: ACON utility step for context compression; an optional flag also counts runs that succeeded but took 1.5x more steps

## History
- 2026-11-16 b29: created from ACON
