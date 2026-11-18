---
name: Run the reference solution through the harness first
aliases: [oracle agent, known-good run]
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run the task's reference solution through the same harness in place of a model, to prove the task is solvable and the tests pass on a known-good answer before any agent is scored.

## Sources
- notes/items/gh-harbor-framework-harbor.md, notes/items/gh-harbor-framework-terminal-bench-2.md: Harbor's oracle agent runs solution/solve.sh, no model
- notes/items/arxiv-org-abs-2610-36952.md: reference fixes run first; failing, timed-out or already-passing tasks dropped (328 of 501 BugsInPy bugs kept)
- notes/items/gh-veriker-admit-only-what-rederives.md: a reference solver must score 1.0 on every instance before any model runs
- notes/items/arxiv-org-abs-2601-11868.md: Terminal-Bench CI: oracle must pass, a no-op agent fail
- notes/items/arxiv-org-abs-2603-02277.md: model told to run the reference exploit
- notes/items/arxiv-org-abs-2603-11337.md: proposed: a fixed output graded each generation, known score expected
- notes/items/gh-ethz-spylab-agentdojo.md: references replayed with no model; attacks refuse to run until all pass
- notes/items/arxiv-org-abs-2412-02883.md: TDD-Bench dropped 44 instances whose reference tests failed its own grader
- notes/items/arxiv-org-abs-2507-02825.md: ABC II.7-II.8
- notes/items/gh-benchflow-ai-skillsbench.md:
- notes/items/gh-egnaro9-evalmut.md: green baseline before mutating
- notes/items/gh-malusamayo-crbugbench.md: each task ships an oracle review restating the ground truth, only to check the grading wiring scores 1.0
- sources/repos/egnaro9__evalmut.md: evalmut/runner.py raises when a grader fails its own reference output and names the case, instead of mutating it
- sources/repos/ethz-spylab__agentdojo.md: suite check fails a task whose ground truth does not solve it or that is not injectable, and checks each injection task's ground truth
- sources/repos/harbor-framework__harbor.md: an oracle agent runs each task's reference solution before parity runs, to sanity-check the verifier
- sources/repos/harbor-framework__terminal-bench-2.md: README says to test the setup by running the dataset's oracle solutions; tasks also had hours of human and LM-assisted validation
- sources/repos/langchain-ai__skills-benchmarks.md: convert_task.py ships each task with an oracle solve.sh that drops the known-good artifact in place; the verifier writes a binary reward of 1 or 0
- sources/repos/malusamayo__CRBugBench.md: repo study; solve.sh restates the known defect so every judge scores it detected; an upper bound, not a baseline
- sources/repos/microsoft__Loopsbench.md: a contributed task is accepted only after static checks (acyclic requirement graph, provenance fields, gold-patch paths) and an oracle agent run of its gold patches in the same harness
- sources/repos/thunlp__DebugBench.md: seed solutions are first run through the same online judge used for scoring, so each bug has an oracle known to pass

## History
- 2026-11-16 b8: created from Harbor
- 2026-11-16 b10: Sources line from the reasoning-cost study; statement unchanged
- 2026-11-16 b15: Sources line from veriker admit-only-what-rederives
- 2026-11-16 b17: Sources line from Terminal-Bench 2.0; statement unchanged
- 2026-11-16 b17: Sources line from SandboxEscapeBench; statement unchanged
- 2026-11-16 b17: Sources line from RewardHackingAgents; statement unchanged
- 2026-11-16 b21: Sources line from AgentDojo; statement unchanged
- 2026-11-16 b21: Terminal-Bench 2.0 task repo added to the Harbor Sources line (same oracle mechanism; body at cap); statement unchanged
- 2026-11-16 b25: Sources line from TDD-Bench Verified; two glosses shortened for room
- 2026-11-16 b26: Sources line from the ABC checklist paper; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 3 lines counted (duplicate Harbor, reasoning-cost and veriker lines merged; one shortened)
- 2026-11-16 f-b26: verifier b26 (log 3265): records that b26 reworded the Harbor line ('instead of a model' to ', no model'; wording only); statement unchanged
- 2026-11-16 b31: Sources line from the SkillsBench repo; statement unchanged
- 2026-11-16 f-b27: Sources line from evalmut, merged from green-baseline-before-mutating (verifier b27, log 3531): the same known-good-run control; statement unchanged
- 2026-11-16 f-b27: arxiv-org-abs-2610-36952 Sources gloss shortened for room (wording only)
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-17 b68: Sources line from CRBugBench
- 2026-11-17 b122: Sources line from the evalmut repo note
- 2026-11-17 b124: Sources line from the AgentDojo repo study
- 2026-11-17 f-b122: verifier b122 (log 17004): evalmut repo Sources line removed; the earlier evalmut line already cites its green baseline before mutating
- 2026-11-17 b130: Sources line from the Harbor repo study
- 2026-11-17 b130: Sources line from the Terminal-Bench 2.0 repo study
- 2026-11-18 b137: Sources line from the skills-benchmarks repo study
- 2026-11-18 b140: Sources line from the LoopsBench repo study
- 2026-11-18 b159: Sources line from the DebugBench repo study; statement unchanged
