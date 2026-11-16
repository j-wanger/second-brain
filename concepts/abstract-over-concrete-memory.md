---
name: Abstract memory transfers, concrete memory misleads
aliases: []
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "what form stored experience should take", conditions: null, evidence: "Memp ALFWorld GPT-4o: no memory 42.1, script 56.4, trajectory 74.3, both 77.9 (single runs); AWM: abstract workflows beat retrieved concrete examples (section 3.2.1); SWE-Bench-CL: patches across issues in one repo share little text (Jaccard 0.11); MTL cross-domain coding: insight 0.560 > summary 0.546 > workflow 0.538 > trajectory 0.534 vs 0.523 zero-shot, small benchmarks, no significance test", cost: "abstraction step"}
relations:
  - {to: experience-copying, type: overlaps, why: "shared: agents copy concrete past cases; differs: this says abstract to transfer, that one says copying spreads errors unless records are gated"}
  - {to: stateless-subagents, type: contrasts, why: "a memory that fails may fail for being too concrete, not for being memory"}
---
Experience stored in general form (working habits, steps with placeholders) transfers to unseen tasks. Concrete trajectories help most on near-duplicate tasks and bias the agent toward the old case elsewhere; storing both did best in one study.

## Implementations
- notes/items/arxiv-org-abs-2409-07429.md: AWM placeholders such as {product-name} beat full past trajectories as examples
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL finds concrete past patches have little to copy across coding tasks
- notes/items/arxiv-org-abs-2508-06433.md: Memp: verbatim trajectories beat scripts on ALFWorld, scripts generalize better to the unseen split, both together best
- notes/items/arxiv-org-abs-2512-13564.md: memory survey splits experiential memory into case (raw episodes), strategy (workflows, insights) and skill (executable code)
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning: across coding domains, habits (inspect, edit, verify) carried the gain; trajectories hurt 2 of 6 benchmarks
- bound: notes/items/arxiv-org-abs-2605-12978.md: memory collapse: raw trajectories beat every abstraction regime on ARC; lessons lost their applicability conditions

## History
- 2026-11-15 b1: created from AWM
- 2026-11-15 b1: refined with SWE-Bench-CL; statement unchanged, adds that in code tasks concrete records rarely match closely enough to help
- 2026-11-15 b2: bounded with Memp (concrete wins on near-duplicates; store both); memory survey adds a third level, executable skill
- 2026-11-15 b2: Memory Transfer Learning widened "general steps" to "general form" (habit insights beat workflows); bounded by memory collapse (abstraction that drops applicability misleads)
- 2026-11-15 s1: project content moved to consumption layer
