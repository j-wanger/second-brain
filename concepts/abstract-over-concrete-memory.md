---
name: Abstract memory transfers, concrete memory misleads
aliases: []
kind: principle
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "what form stored experience should take", conditions: null, evidence: "Memp ALFWorld GPT-4o: no memory 42.1, script 56.4, trajectory 74.3, both 77.9 (single runs); AWM: abstract workflows beat retrieved concrete examples (section 3.2.1); SWE-Bench-CL: patches across issues in one repo share little text (Jaccard 0.11)", cost: "abstraction step"}
  - {hub: na-na, edge: applies_to, part: "possible reason past memories did not help builders; test case, strategy and skill variants of one experience gene", conditions: "a null result at one abstraction level does not close the question", evidence: "inferred", cost: null}
relations:
  - {to: experience-copying, type: overlaps, why: "shared: agents copy concrete past cases; differs: this says abstract to transfer, that one says copying spreads errors unless records are gated"}
  - {to: stateless-subagents, type: contrasts, why: "suggests memory failed for being too concrete, not for being memory"}
---
Experience stored as general steps with placeholders transfers to unseen tasks. Concrete trajectories help most on near-duplicate tasks and bias the agent toward the old case elsewhere; storing both did best in one study.

## Implementations
- notes/items/arxiv-org-abs-2409-07429.md: AWM placeholders such as {product-name} beat full past trajectories as examples
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL finds concrete past patches have little to copy across coding tasks
- notes/items/arxiv-org-abs-2508-06433.md: Memp: verbatim trajectories beat scripts on ALFWorld, scripts generalize better to the unseen split, both together best
- notes/items/arxiv-org-abs-2512-13564.md: memory survey splits experiential memory into case (raw episodes), strategy (workflows, insights) and skill (executable code)

## History
- 2026-11-15 b1: created from AWM
- 2026-11-15 b1: refined with SWE-Bench-CL; statement unchanged, adds that in code tasks concrete records rarely match closely enough to help
- 2026-11-15 b2: refined with Memp; bounded: concrete trajectories win on near-duplicate tasks, so the rule is about transfer to unseen tasks, and both forms can be stored together
- 2026-11-15 b2: refined with the memory survey; statement unchanged; adds a third level (skill: executable code) and the na-na condition that one null level is not a null result
