---
name: Agents on one task share full traces, not just messages
aliases: [share full agent traces]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: single-writer-agents, type: overlaps, why: "both answer conflicting unstated choices between agents on one task; this one passes the earlier decisions along, that one keeps a single writer"}
---
When several agents work on one task, pass each one the full trace of earlier actions, not just a task message. Earlier turns and tool calls carry decisions a copied task leaves out.

## Implementations
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: the post's first principle; copying the task into two subagents still left them making different unstated style choices (a toy example, unmeasured)
- bound: notes/items/cognition-ai-blog-dont-build-multi-agents.md: the same vendor's follow-up reports its reviewer works best with a clean context that reads only the diff, against sharing full traces

## History
- 2026-11-16 f-b9: created from Cognition's multi-agent posts (verifier b9: trace sharing is a separate claim from single-writer-agents); the trace-sharing Implementations line and the clean-context bound moved here from single-writer-agents
