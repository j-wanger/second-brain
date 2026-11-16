---
name: Agent-writable persistent state is an attack surface
aliases: [memory poisoning, CIK (capability, identity, knowledge), write channels, false precedent]
kind: principle
parent: null
hubs:
  - {hub: agent-security, edge: used_for, part: "where a poisoned instruction can persist", conditions: "agent loads files every session and may edit them; tested on one live install, 12 scenarios", evidence: "OpenClaw: baseline attack success 10-37%, one poisoned dimension 64-74%; memory writes accepted 87.5-100%; script payloads succeeded 63.8% even with the best text defense; MPBench (one open model, 2 agents): poisoned writes 34% and 67%, and 17% and 65% of those changed a later session; MemSecBench (24 configurations, single runs): persisted 84.2%, full write-to-harm chain 50.3%, largest drop at adoption (recalled 76.1%, adopted 53.7%)", cost: null}
  - {hub: agent-memory, edge: used_for, part: "risk of letting the agent write its own memory", conditions: null, evidence: "same", cost: null}
relations:
  - {to: keep-loaded-context-small, type: supports, why: "errors in what is loaded every turn spread; a poisoned file is the worst case"}
  - {to: deterministic-memory-validator, type: supports, why: "the write boundary is where a guard can act"}
---
Persistent state an agent both loads and writes lets one poisoned write act in later sessions. Every write path counts, including compaction summaries and skill creation; state that runs as code bypasses text defenses.

## Implementations
- notes/items/arxiv-org-abs-2604-04759.md: CIK-Bench splits state into capability (skills with scripts), identity and knowledge files; injects via a self-edit, triggers in a new session, and grades by external side effects
- notes/items/arxiv-org-abs-2606-04329.md: MPBench maps four write channels (explicit save, keep-relevant policy, compaction, experience-to-skill) and six attack classes, half of which read like normal content
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench follows one poison from write through a later unrelated task to a real side effect and a cleanup, with seven checkpoints
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros constitution file is re-read every loop through a path that cannot be truncated and that ordinary tools cannot write (the mitigation)

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
- 2026-11-15 b3: refined with MPBench; statement now names every write path, including compaction and skill creation, as part of the surface
- 2026-11-15 b3: refined with MemSecBench; statement unchanged; first end-to-end write-to-harm rate
- 2026-11-15 b3: refined with Ouroboros; statement unchanged; a read-only always-loaded core
