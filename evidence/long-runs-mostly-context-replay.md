---
name: Long agent runs spent nearly all tokens replaying context
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In 2-10 hour coding runs, 99.5% of tokens were context replay, and 6-18% of tool calls were pure waste, such as re-reading the same path.

## Sources
- notes/items/arxiv-org-abs-2606-07682.md: SWE-Marathon section 5.2, 1,300 rollouts

## History
- 2026-11-16 b33: created from SWE-Marathon
