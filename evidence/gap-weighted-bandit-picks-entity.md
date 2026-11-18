---
name: A discounted bandit weighted by pass-rate gap picks which part to refine
kind: technique
attached_to:
  - {to: refine-callees-before-callers, as: technique}
---
Among parts that fail and whose callees are solved or exhausted, choose the next one to refine with a discounted UCB bandit, scoring each arm's mean plus exploration times that part's pass-rate gap.

## Sources
- sources/repos/ccsnow127__SpecForge.md: bandit.py and eligibility.py; discount gamma 0.95 in configs/default.yaml

## History
- 2026-11-17 b118: created from the SpecForge repo
