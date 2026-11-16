---
name: A fixed threshold, not the agent, decides when to wake it
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Wake a long-running agent session on a fixed, deterministic threshold, such as a listener lag above 50,000 jobs, rather than having the agent judge when to act.

## Sources
- notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md: one long-running session pinged its owner at the threshold; unmeasured

## History
- 2026-11-16 b34: created from the test impact analysis post
