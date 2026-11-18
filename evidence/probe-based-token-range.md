---
name: Estimate an eval run's tokens as a range from a measured probe
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Before a paid eval run, estimate tokens from measured runs: sum of task means if all were measured; otherwise a range, every task as small as the smallest to as large as the largest, narrowed by a declared heavy-task count.

## Sources
- sources/repos/anthropics__single-agent-loop-kit.md: skill/scripts/estimate.py; probe the heaviest expected task too; the figure is only as good as the declared count

## History
- 2026-11-17 b114: created from the single-agent-loop-kit repo study
