---
name: Call a specialist as a tool unless it should own the rest of the turn
aliases: [agents as tools versus handoffs, nested run or transfer]
kind: tradeoff
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations: []
---
Call a specialist agent as a tool when it does a bounded subtask and the caller should keep the conversation; hand off when routing is the workflow and the specialist should own the rest of the turn.

## Implementations
- sources/repos/openai__openai-agents-python.md: one agent SDK offers both; an agent called as a tool runs a nested run with its own turn loop, turn limit and approvals, while a handoff transfers the turn (unmeasured)
- sources/repos/strictdoc-project__strictdoc.md: in embedded mode, when another agent uses the writing skill as one step, it runs its draft-audit loop internally and returns only the final text (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study; no idea covers who owns the conversation when work passes to a specialist
- 2026-11-18 b158: StrictDoc embedded-mode line added; statement unchanged
