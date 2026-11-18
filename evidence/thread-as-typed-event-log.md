---
name: Keep the agent's state as a typed event list
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep the agent's whole state as a list of typed events, serialized into one message for the model; derive execution state, such as awaiting approval, from the last event, so a thread can be forked or resumed.

## Sources
- notes/items/gh-humanlayer-12-factor-agents.md: walkthrough/10-agent.ts, Thread.serializeForLLM; unmeasured
- sources/repos/humanlayer__12-factor-agents.md: second study: workshop agent.ts serializes each event as a block named by its intent with key: value lines; awaitingHumanResponse reads the last event

## History
- 2026-11-16 b60: created from the 12-Factor Agents repo study
- 2026-11-17 b131: Sources line from the 12-factor agents repo study
