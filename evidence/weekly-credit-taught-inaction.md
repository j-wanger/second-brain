---
name: A per-week credit valued against a long horizon taught the policy to act less
kind: finding
attached_to:
  - {to: credit-calls-not-episodes, as: evidence-}
---
In a long-horizon business simulation, weekly credit under a 26-week value horizon was negative in 70 of 71 weeks, because no week of growth scored positive, so the trained policy learned to act less.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/sao/examples/ceobench/README.md; one rollout per arm, seed 42, temperature 1.0, local simulator roles, an earlier harness form

## History
- 2026-11-17 b95: created from the Reef repo study
