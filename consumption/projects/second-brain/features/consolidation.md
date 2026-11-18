---
type: feature
name: "Consolidation by the admission test"
project: second-brain
status: built
implemented_in: ["CONSOLIDATE.md", "PROCESS.md", "scripts/consolidate.py", "scripts/consolidate_plan.py"]
governed_by:
  - {concept: lesson-reach-needs-independent-cases, status: partial, how: "Part 3 of the admission test asks for two independent sources or the owner's signature; pass 1 kept single-source rules as keep with a note, so the part is advisory.", check: "none"}
  - {concept: independent-verifier, status: met, how: "Agents only propose merge, demote or drop; a decision enters the plan only if two verifiers both accept it, and conflicts go to an arbiter.", check: "./sb consolidate_plan"}
  - {concept: deterministic-baseline-first, status: met, how: "Code applies accepted decisions in a safe order, moves every source line, alias and reference, and refuses signed ideas without --owner.", check: "./sb consolidate"}
  - {concept: propagate-invalidation, status: partial, how: "References move to the surviving idea, including features' governed_by; the feature keeps its old how and status, unmarked for re-check against the new idea.", check: "scripts/consolidate.py"}
  - {concept: select-changes-with-the-deployed-agent, status: gap, how: "No replay of ingest with the consolidated store shows the pass helps resolvers; it is judged only by verifiers and govcheck.", check: "none"}
  - {concept: note-is-a-bet, status: partial, how: "Ideas that fail the test are retired to evidence, but by kind and support, not by how they were later used.", check: "none"}
---
A pass applies the idea admission test to every live idea: agents propose keep, merge, demote or drop, two verifiers must both accept, and code applies the result. Pass 2 tests governing level; signed ideas wait for the owner.

## Gaps
- lesson-reach-needs-independent-cases: single-source rules are kept with a note, not demoted.
- propagate-invalidation: retargeted feature citations keep their old verdict with no re-check mark.
- select-changes-with-the-deployed-agent: the consolidated store is never replayed against ingest tasks.
- note-is-a-bet: retirement is by the test, not by later outcomes.

## Wanted demoted ideas
- gate-consolidation-on-replayed-tasks (technique on select-changes-with-the-deployed-agent): it is the direct rule for this pass, replay held-out tasks under old and new memory and keep only changes that score better.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
