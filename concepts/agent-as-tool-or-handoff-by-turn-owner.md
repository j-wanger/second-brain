---
name: Make responsibility clear when a specialist joins
aliases: [agents as tools versus handoffs, nested run or transfer]
kind: tradeoff
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations: []
---
Make responsibility clear when a specialist joins: it can return a bounded result while the caller stays responsible, or a successor can take ownership. Tools, messages or shared records can support either; no calling mechanism is required.

## Implementations
- sources/repos/openai__openai-agents-python.md: one agent SDK offers both; an agent called as a tool runs a nested run with its own turn loop, turn limit and approvals, while a handoff transfers the turn (unmeasured)
- sources/repos/strictdoc-project__strictdoc.md: in embedded mode, when another agent uses the writing skill as one step, it runs its draft-audit loop internally and returns only the final text (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study; no idea covers who owns the conversation when work passes to a specialist
- 2026-11-18 b158: StrictDoc embedded-mode line added; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/11 (sources/owner/2026-11-26-walkthrough-harness-engineering-11-handoffs-and-continuation.md); reviewer-accepted wording (review/harness-engineering-11-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
