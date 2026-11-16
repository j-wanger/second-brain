---
name: Take proposals as a schema whose evidence IDs code checks
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
A proposer returns structured JSON: a hypothesis, changes limited to allowed keys, and evidence IDs that must come from this round's experience. A no_change action with a reason is legal, so the proposer is not forced to invent a change.

## Sources
- notes/items/gh-quqxui-rsi-flow.md: RSI-Flow's proposal validation; the proposer runs read-only with tools off and an output schema; unmeasured

## History
- 2026-11-16 b23: created from RSI-Flow
