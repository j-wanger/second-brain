---
name: Advice works best as a checklist run before acting
aliases: [action-level checklist, GuardianClaw]
kind: pattern
parent: enforce-advice-at-action-points
hubs:
  - {hub: agent-security, edge: used_for, part: "the form a safety instruction takes", conditions: "only when loaded at session start; left for the agent to find it cut attacks under 10%; one model, 12 scenarios", evidence: "OpenClaw: checklist beat the same advice as memory facts or as principles", cost: "one short file in context"}
relations:
  - {to: memory-timing-schedule, type: supports, why: "the checklist worked only when its timing was at start"}
---
The agent runs the advice itself, as a short checklist before each risky action (intent, reversibility, scope); this beat the same advice as stored facts or principles.

## Implementations
- notes/items/arxiv-org-abs-2604-04759.md: GuardianClaw pre-action checklist skill vs safety facts in MEMORY.md vs principles in AGENTS.md

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
- 2026-11-15 b3: placed under new parent enforce-advice-at-action-points (TellOnce); statement cut to what it adds: the agent runs the check itself
