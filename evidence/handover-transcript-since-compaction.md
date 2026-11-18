---
name: Hand a task to another harness as its transcript since the last compaction
kind: technique
attached_to:
  - {to: share-full-traces-between-agents, as: technique}
---
To hand a task to a different agent harness, convert the native transcript, from the last compaction summary on, into one shared record set; refuse the handover when over 50% of records are unparseable.

## Sources
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: src/agents/harness.ts and handover.ts; the next harness gets the quoted transcript in the same checkout
- sources/repos/electric-dragon-80000v__pi-cowboy.md: handover.ts keeps user and assistant turns from the latest compaction, drops thinking and tool calls, quotes the session after an order to read the checkout, and refuses past a 0.5 excluded ratio

## History
- 2026-11-16 b45: created from the pi-cowboy study
- 2026-11-17 b122: Sources line from the pi-cowboy repo note
