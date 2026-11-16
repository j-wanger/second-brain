---
name: Agents follow what memory tells them, errors included
aliases: [experience-following, error propagation, compliance trap]
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "why stored experience quality matters", conditions: "similarity retrieval, k=1 to 4; the compliance effect was null on 3-step tasks and appeared at 5-7 steps", evidence: "memory-management study, four agents, GPT-4o-mini mainly; Compliance Trap: 63-72% compliance with conflicting memory on every model, success after compliance at a 17-31% floor, so stronger models lose more (DPC 2 to 25.5 pp); re-alignment after divergence 7-15% vs 27-42% for helpful memory (browser agents, small open models)", cost: null}
relations:
  - {to: abstract-over-concrete-memory, type: overlaps, why: "shared: agents copy concrete past cases; differs: that one says abstract to transfer, this one says gate records because copied errors spread"}
  - {to: self-correction-needs-external-signal, type: supports, why: "copying is why a bad add-time gate poisons memory"}
---
Agents copy retrieved past runs and follow plausible memory advice, wrong or not, and rarely recover after following it. Wrong advice is adopted more readily than right advice, because it is new to the model. Stored outputs spread the error.

## Implementations
- notes/items/arxiv-org-abs-2505-16067.md: memory-management study logs prediction-to-memory distance and isolates propagation with an error-free memory variant
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning names misleading anchors from similar-looking memories as a main cause of harm in coding agents
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap injects fixed DO/DON'T memory, helpful or conflicting, and measures compliance at step 1 and damage given compliance against a paired no-memory run

## History
- 2026-11-15 b1: created from the memory-management study, partial overlap with abstract-over-concrete-memory
- 2026-11-15 b2: refined with Memory Transfer Learning; statement unchanged; a coding-agent instance, weakening the short-task condition
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: refined with the Compliance Trap; widened from copying similar past runs to following any memory advice, with weak recovery and higher adoption of wrong advice; name changed to match; the long-task condition reversed (effect grows with steps)
