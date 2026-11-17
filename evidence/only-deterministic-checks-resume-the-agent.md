---
name: Only deterministic checks resume an agent automatically
kind: technique
attached_to:
  - {to: flaky-results-mislead-agents, as: technique}
---
Let only deterministic checks resume an agent automatically; rerun a failing nondeterministic test once at the same tree first, and send a pass on rerun to the flake record, never to the agent.

## Sources
- notes/items/tianpan-co-blog-2026-07-02-flaky-tests-poison-agent-loops.md: the note author's proposal, untested

## History
- 2026-11-16 b48: created from Tian Pan's flaky-tests-poison-agent-loops post
