---
name: A fixed threshold, not the agent, decides when to wake it
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Wake a long-running agent session on a fixed, deterministic threshold, such as a listener lag above 50,000 jobs, rather than having the agent judge when to act.

## Sources
- notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md: one long-running session pinged its owner at the threshold; unmeasured
- notes/items/gh-asheshgoplani-agent-deck.md: standing orders: a timer runs a shell check with a 60 s timeout and no model, and wakes the supervising agent only when the output fingerprint changes

## History
- 2026-11-16 b34: created from the test impact analysis post
- 2026-11-16 b44: Sources line added from agent-deck
