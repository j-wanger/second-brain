---
name: Harness middleware can change tools and prompt before each call
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
Package harness behaviours as ordered middleware that can change the tool list and system prompt before each model call, which a plain tool cannot do.

## Sources
- notes/items/gh-langchain-ai-deepagents.md: graph.py create_deep_agent and libs/ARCHITECTURE.md; unmeasured

## History
- 2026-11-16 b60: created from the Deep Agents repo study
