---
type: feature
name: "Consolidation by the admission test"
project: second-brain
status: built
implemented_in: ["CONSOLIDATE.md", "PROCESS.md", "scripts/consolidate.py", "scripts/consolidate_plan.py"]
governed_by:
  - {concept: lesson-reach-needs-independent-cases, status: partial, how: "Part 3 of the admission test asks for two independent sources or the owner's signature. Lint counts them per unsigned idea, own lines plus attached evidence, one repository once (A3 warning). The b176 second-source pass took the 33 single-source ideas: 11 gained an independent second source, 2 were demoted to techniques, both verifiers agreeing on every decision; 20 remain flagged for the owner.", check: "./sb lint"}
  - {concept: independent-verifier, status: met, how: "Agents only propose merge, demote or drop; a decision enters the plan only if two verifiers both accept it, and conflicts go to an arbiter.", check: "./sb consolidate_plan"}
  - {concept: deterministic-baseline-first, status: met, how: "Code applies accepted decisions in a safe order, moves every source line, alias and reference, and refuses signed ideas without --owner.", check: "./sb consolidate"}
  - {concept: propagate-invalidation, status: met, how: "References move to the surviving idea, including features' governed_by; a moved feature citation is set to partial, its how is prefixed and a Gaps line added saying it moved from the old idea and needs a re-check.", check: "scripts/consolidate.py"}
  - {concept: select-changes-with-the-deployed-agent, status: gap, how: "No replay of ingest with the consolidated store shows the pass helps resolvers; it is judged only by verifiers and govcheck.", check: "none"}
  - {concept: note-is-a-bet, status: partial, how: "Ideas that fail the test are retired to evidence, but by kind and support, not by how they were later used.", check: "none"}
---
A pass applies the idea admission test to every live idea: agents propose keep, merge, demote or drop, two verifiers must both accept, and code applies the result. Pass 2 tests governing level; signed ideas wait for the owner.

## Gaps
- lesson-reach-needs-independent-cases: 20 unsigned ideas still rest on one source (lint A3), held because no parent covers them and retiring is the owner's call; the count warns, it does not block a new idea.
- select-changes-with-the-deployed-agent: the consolidated store is never replayed against ingest tasks.
- note-is-a-bet: retirement is by the test, not by later outcomes.

## Wanted demoted ideas
- gate-consolidation-on-replayed-tasks (technique on select-changes-with-the-deployed-agent): it is the direct rule for this pass, replay held-out tasks under old and new memory and keep only changes that score better.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-18 r3: updated from today's runs and process changes (propagate-invalidation partial to met: moved citations are marked partial with a re-check Gaps line; lesson-reach-needs-independent-cases now counted by code per check-repo-double-ingest, still advisory)
- 2026-11-22 r: lesson-reach-needs-independent-cases: b176 second-source pass (33 to 20 single-source) and lint A3 warning; stays partial
