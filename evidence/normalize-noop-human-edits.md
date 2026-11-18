---
name: Send an unchanged edit as accept and drop an empty reply
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Before resuming a paused agent with a person's decision, send an edit that changed nothing as an accept, and drop a free-text reply left empty, so the agent receives the reviewer's actual decision rather than a no-op.

## Sources
- sources/repos/langchain-ai__agent-inbox.md: hooks/use-interrupted-actions.tsx (unmeasured)

## History
- 2026-11-18 b136: created from the agent-inbox repo study
