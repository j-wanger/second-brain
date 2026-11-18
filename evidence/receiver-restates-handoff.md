---
name: The receiving agent restates a handoff before acting
kind: technique
attached_to:
  - {to: share-full-traces-between-agents, as: technique}
---
A stuck agent writes a structured handoff, and the agent that receives it must restate it before acting.

## Sources
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: I-PASS handoff rule; unmeasured

## History
- 2026-11-16 b52: created from the Cockroach Labs agent pipeline post
