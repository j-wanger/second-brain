---
name: Advice works best as a checklist run before acting
aliases: [action-level checklist, GuardianClaw]
kind: pattern
parent: null
hubs:
  - {hub: agent-security, edge: used_for, part: "the form a safety instruction takes", conditions: "only when loaded at session start; left for the agent to find it cut attacks under 10%; one model, 12 scenarios", evidence: "OpenClaw: checklist beat the same advice as memory facts or as principles", cost: "one short file in context"}
relations:
  - {to: memory-timing-schedule, type: supports, why: "the checklist worked only when its timing was at start"}
---
The same advice worked better as a short checklist the agent runs before each risky action (intent, reversibility, scope) than as stored facts or general principles.

## Implementations
- notes/items/arxiv-org-abs-2604-04759.md: GuardianClaw pre-action checklist skill vs safety facts in MEMORY.md vs principles in AGENTS.md

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
