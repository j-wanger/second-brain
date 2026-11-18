---
name: A thinking model can spend its whole reply cap on reasoning
kind: principle
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations: []
---
A thinking model can spend its whole output-token cap on reasoning and return empty content, most easily on small calls with a tight cap. For short structured calls, turn thinking off.

## Implementations
- sources/repos/anjilab__agent-handoff-debt.md: the handoff summarizer turns thinking off for small JSON summarization calls to Qwen, since reasoning can use up the cap and leave empty content (unmeasured)

## History
- 2026-11-17 b113: created from the Handoff Debt repository; thinking-model-empty-at-reply-cap (evidence+) attached
