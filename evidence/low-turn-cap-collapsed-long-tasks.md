---
name: A turn cap set too low collapsed reward on long tasks
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: size-the-step-cap, as: evidence+}
---
On 5 long coding tasks with 3 runs each, a 50-turn cap gave mean reward 0.155 with 86.7% of trials hitting it; 75 gave 0.507, 90 gave 0.502 and no cap 0.659. One task needed 171 and 180 turns.

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/investigations/codeprobe-4cl6/uncapped.md; one model; the 75 to uncapped gap is not separable at N=3; a wall-clock guard still killed one uncapped trial; baselines reused from an earlier run

## History
- 2026-11-18 b155: created from the codeprobe repo study
- 2026-11-19 b168: attached to size-the-step-cap as evidence+ (promotion pass): a cap below what the long tasks needed collapsed reward
