---
name: Self-correction needs an external signal
aliases: [success filter for learned memory]
kind: principle
parent: independent-verifier
hubs:
  - {hub: agent-self-correction, edge: used_for, part: "knowing whether a revision is better, when to stop, and which runs to learn from", conditions: null, evidence: "Reflexion ablation: reflection without tests 0.52 vs base 0.60; AWM reports wrong judge labels poison workflow memory; DC self-graded curator spreads wrong heuristics, small models lose; memory study: add-all below no memory on all 4 agents, strict ground-truth gate best, fine-tuned judge in between", cost: null}
relations:
  - {to: verbal-reflection-on-failure, type: supports, why: "bounds when reflection helps"}
  - {to: induce-routines-from-successes, type: supports, why: "induction is only as good as its success label"}
---
When an agent revises or learns from its own runs, the outside check (tests, environment result) also picks what it learns from. Without one it gets worse: it cannot tell when to stop, and wrong success labels poison lessons.

## Implementations
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion ablation; reflecting without tests scored below no reflection at all
- notes/items/arxiv-org-abs-2409-07429.md: AWM learns workflows only from runs an LLM judge marks successful; wrong labels poison memory
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet curator grades its own answers with no oracle; wrong heuristics spread to nearby problems
- notes/items/arxiv-org-abs-2505-16067.md: memory-management study; adding every run to memory scored below never adding, strict outcome gate best
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL stores failed attempts unfiltered; memory on par or worse (weak, confounded harness)
- notes/items/arxiv-org-abs-2508-06433.md: Memp validation update stores only reward-1 runs; reflect lets an LLM rewrite a procedure after failure with no check (the case to avoid)
- notes/items/arxiv-org-abs-2606-04329.md: MPBench false-precedent class: a saved 'we always do X' from a wrong run poisons later runs with no attacker, the honest version of an ungated write

## History
- 2026-11-15 b1: created from Reflexion; widened with AWM from revising to learning across runs (bad labels corrupt stored lessons); further evidence from Dynamic Cheatsheet, the memory-management study (cleanest: four agents) and SWE-Bench-CL (weak)
- 2026-11-15 b2: refined with Memp; statement unchanged; another reward-gated store, and an unchecked LLM rewrite as the risky alternative
- 2026-11-15 s1: placed under independent-verifier (supports relation was really parent-child); statement now says what it adds: the check also gates what is learned; project content moved to consumption layer
- 2026-11-15 b3: refined with MPBench; statement unchanged; an ungated lesson write is the same failure as a poisoning attack
