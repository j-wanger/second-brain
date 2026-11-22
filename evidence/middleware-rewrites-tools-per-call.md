---
name: Harness middleware can change tools and prompt before each call
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
  - {to: extension-placement-sets-its-reach, as: technique}
---
Package harness behaviours as ordered middleware that can change the tool list and system prompt before each model call, which a plain tool cannot do.

## Sources
- notes/items/gh-langchain-ai-deepagents.md: graph.py create_deep_agent and libs/ARCHITECTURE.md; unmeasured

## History
- 2026-11-16 b60: created from the Deep Agents repo study
- 2026-11-16 f-b60: moved from learn-the-context-policy to memory-timing-schedule (verifier b60, log 9260): the middleware is a fixed, hand-ordered stack with nothing learned; per-call hooks set when content is exposed
- 2026-11-22 b176: also attached to extension-placement-sets-its-reach as technique (second-source pass: an independent second source for that idea; both verifiers accepted)
