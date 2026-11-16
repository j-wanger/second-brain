---
name: Agent-writable persistent state is an attack surface
aliases: [memory poisoning, CIK (capability, identity, knowledge)]
kind: principle
parent: null
hubs:
  - {hub: agent-security, edge: used_for, part: "where a poisoned instruction can persist", conditions: "agent loads files every session and may edit them; tested on one live install, 12 scenarios", evidence: "OpenClaw: baseline attack success 10-37%, one poisoned dimension 64-74%; memory writes accepted 87.5-100%; script payloads succeeded 63.8% even with the best text defense", cost: null}
  - {hub: agent-memory, edge: used_for, part: "risk of letting the agent write its own memory", conditions: null, evidence: "same", cost: null}
relations:
  - {to: keep-loaded-context-small, type: supports, why: "errors in what is loaded every turn spread; a poisoned file is the worst case"}
  - {to: deterministic-memory-validator, type: supports, why: "the write boundary is where a guard can act"}
---
Files an agent loads every session and may also edit let one poisoned write act in a later session. State that runs as code bypasses the model, so text defenses cannot stop it.

## Implementations
- notes/items/arxiv-org-abs-2604-04759.md: CIK-Bench splits state into capability (skills with scripts), identity and knowledge files; injects via a self-edit, triggers in a new session, and grades by external side effects

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
