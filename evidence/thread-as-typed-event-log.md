---
name: Keep the agent's state as a typed event list
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep the agent's whole state as a list of typed events, serialized into one message for the model; derive execution state, such as awaiting approval, from the last event, so a thread can be forked or resumed.

## Sources
- notes/items/gh-humanlayer-12-factor-agents.md: walkthrough/10-agent.ts, Thread.serializeForLLM; unmeasured

## History
- 2026-11-16 b60: created from the 12-Factor Agents repo study
