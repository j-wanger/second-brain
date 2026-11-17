---
name: Offer a few task-shaped tools, not one per API endpoint
aliases: [fewer tools, consolidated tools, distinct tool purposes]
kind: principle
parent: tool-interface-is-context
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: removing tools can help; differs: that one removes aids a stronger model outgrew, this one merges overlapping tools for any model"}
---
Applied to the tool set: offer a few tools, each matching a task the agent does, rather than one per API endpoint. Overlapping tools distract the agent.

## Implementations
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: search_logs instead of read_logs, schedule_event instead of three list and create calls (unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post as a child of tool-interface-is-context
