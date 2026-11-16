---
name: Run the reference solution through the harness first
aliases: [oracle agent, known-good run]
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run the task's reference solution through the same harness in place of a model, to prove the task is solvable and the tests pass on a known-good answer before any agent is scored.

## Sources
- notes/items/gh-harbor-framework-harbor.md, notes/items/gh-harbor-framework-terminal-bench-2.md: Harbor's oracle agent runs solution/solve.sh instead of a model
- notes/items/arxiv-org-abs-2610-36952.md: a reasoning-cost study dropped tasks whose reference fix failed, timed out or already passed (328 of 501 BugsInPy bugs kept)
- notes/items/gh-veriker-admit-only-what-rederives.md: a reference solver must score 1.0 on every instance before any model runs
- notes/items/gh-harbor-framework-harbor.md, notes/items/gh-harbor-framework-terminal-bench-2.md: Harbor's oracle agent runs solution/solve.sh, no model
- notes/items/arxiv-org-abs-2610-36952.md: a reasoning-cost study ran each task's reference fix before generation and dropped tasks whose fix failed, timed out or already passed (328 of 501 BugsInPy bugs kept)
- notes/items/gh-veriker-admit-only-what-rederives.md: a reference solver must score 1.0 on every instance before any model runs, with a frozen decision rule and recomputing verifier
- notes/items/arxiv-org-abs-2601-11868.md: Terminal-Bench CI: oracle must pass, a no-op agent fail
- notes/items/arxiv-org-abs-2603-02277.md: the model is told to run the reference exploit
- notes/items/arxiv-org-abs-2603-11337.md: proposed: a fixed output graded each generation, known score expected
- notes/items/gh-ethz-spylab-agentdojo.md: references replayed with no model; attacks refuse to run until all pass
- notes/items/arxiv-org-abs-2412-02883.md: TDD-Bench dropped 44 instances whose reference tests failed its own grader
- notes/items/arxiv-org-abs-2507-02825.md: ABC II.7-II.8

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
