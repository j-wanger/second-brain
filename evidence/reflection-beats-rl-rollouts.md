---
name: Prompt reflection beat RL with far fewer rollouts
aliases: [GEPA vs GRPO]
kind: finding
attached_to:
  - {to: verbal-reflection-on-failure, as: evidence+}
---
Across six tasks, prompt updates written by reflecting on a few traces with text feedback beat GRPO weight training by 6% on average, up to 20%, with up to 35x fewer rollouts.

## Sources
- notes/items/arxiv-org-abs-2507-19457.md: GEPA Tables 1-3; it also beat the prompt optimizer MIPROv2 by over 10%

## History
- 2026-11-16 b6: created from GEPA
