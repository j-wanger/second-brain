---
type: problem
name: agent-security
aliases: [memory poisoning, persistent-state attacks, prompt injection via stored files]
---
How to keep an agent's stored state, skills and tools from being turned against its owner.

## Concepts
- agent-writable-state-is-attack-surface: Agent-writable persistent state is an attack surface
- pre-action-checklist: Advice works best as a checklist run before acting
- diff-persistent-state: Diff persistent state before and after a run
- deterministic-memory-validator: Check memory rules with code, not a model
- write-provenance-gate: Tag every memory write with its source and gate on it
- memory-timing-schedule: When memory is used is a design choice of its own
- selective-repair: A memory repair must remove the bad and keep the good
