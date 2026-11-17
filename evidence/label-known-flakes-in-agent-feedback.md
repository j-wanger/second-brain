---
name: Hide known flakes from the agent's feedback, or label them advisory
kind: technique
attached_to:
  - {to: flaky-results-mislead-agents, as: technique}
---
Before test results reach an agent, hide failures of known flaky tests or label them advisory, so the agent acts only on results the check stands behind.

## Sources
- notes/items/tianpan-co-blog-2026-07-02-flaky-tests-poison-agent-loops.md: one of four proposed mechanisms; unmeasured

## History
- 2026-11-16 b48: created from Tian Pan's flaky-tests-poison-agent-loops post
