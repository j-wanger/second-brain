---
name: Give tools random names to test the description alone
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
To test whether a tool description alone drives selection, give the tools random UUID names so the name carries no signal, and run each query in a fresh session.

## Sources
- notes/items/arxiv-org-abs-2602-18914.md: Section 5.1, Algorithm 2

## History
- 2026-11-17 b73: created from the MCP description-smells paper
