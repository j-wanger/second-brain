---
name: "Abstract memory transfers, concrete memory misleads"
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence+}
  - {to: lesson-states-the-class-not-the-case, as: evidence+}
---
Experience stored in general form (working habits, steps with placeholders) transfers to unseen tasks. Concrete trajectories help most on near-duplicate tasks and bias the agent toward the old case elsewhere; storing both did best in one study.

## Sources
- notes/items/arxiv-org-abs-2409-07429.md: AWM placeholders such as {product-name} beat full past trajectories as examples
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL finds concrete past patches have little to copy across coding tasks
- notes/items/arxiv-org-abs-2508-06433.md: Memp: verbatim trajectories beat scripts on ALFWorld, scripts generalize better to the unseen split, both together best
- notes/items/arxiv-org-abs-2512-13564.md: memory survey splits experiential memory into case (raw episodes), strategy (workflows, insights) and skill (executable code)
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning: across coding domains, habits (inspect, edit, verify) carried the gain; trajectories hurt 2 of 6 benchmarks
- bound: notes/items/arxiv-org-abs-2605-12978.md: memory collapse: raw trajectories beat every abstraction regime on ARC; lessons lost their applicability conditions
- sources/repos/KangsanKim07__MemoryTransferLearning.md: the paper's code README: with one model, insight memory raised mean Pass@3 over 6 benchmarks from 0.523 to 0.560; trajectory memory gave 0.534 and fell on 2 of 6

## History
- 2026-11-15 b1: created from AWM
- 2026-11-15 b1: refined with SWE-Bench-CL; statement unchanged, adds that in code tasks concrete records rarely match closely enough to help
- 2026-11-15 b2: bounded with Memp (concrete wins on near-duplicates; store both); memory survey adds a third level, executable skill
- 2026-11-15 b2: Memory Transfer Learning widened "general steps" to "general form" (habit insights beat workflows); bounded by memory collapse (abstraction that drops applicability misleads)
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-16 s2: moved from concepts/ to evidence/ as a finding attached to induce-routines-from-successes (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 f-b62: also attached as evidence+ to lesson-states-the-class-not-the-case (verifier b62, log 9530): general-form lessons transferring where concrete ones mislead supports stating the class, not the case
- 2026-11-17 b97: Sources line from the Memory Transfer Learning code repo
