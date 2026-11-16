---
name: The agent sets its own tool-call budget under a hard termination it cannot change
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Each subagent sets a tool-call budget for its task and stops on diminishing returns, while the harness terminates it at 20 calls or 100 sources.

## Sources
- notes/items/anthropic-com-engineering-multi-agent-research-system.md: research_subagent.md; self-set budget under 5 to about 15 calls

## History
- 2026-11-16 b41: created from Anthropic's multi-agent research system post
