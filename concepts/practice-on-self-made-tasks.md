---
name: Learn a new environment from practice tasks the agent makes itself
aliases: [self-generated practice tasks, oracle-free memory bootstrapping]
kind: pattern
parent: verbal-reflection-on-failure
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: induce-routines-from-successes, type: overlaps, why: "shared: past runs become reusable lessons for later tasks; differs: here the tasks are invented by the agent and a lesson is banked only when it turned failures into successes"}
  - {to: self-correction-needs-external-signal, type: contrasts, why: "the practice tasks are graded by a model judge against the agent's own success conditions, which that idea says can poison what is learned"}
status: dropped
demoted_to: practice-on-self-made-tasks
---
Applied to a new environment with no labelled tasks: the agent invents practice tasks and keeps a failure diagnosis only when it turns failures into repeated successes. This can teach tool names, call order and answer format.

## Implementations
- notes/items/gh-illuin-tech-daedalus.md: DAEDALUS explores a sandbox copy, emits grounded tasks with success conditions, and banks a heuristic only for tasks solved after at least one failure
- bound: notes/items/gh-illuin-tech-daedalus.md: a lesson banked from successes on the same task can fit only that task; the method trusts a model consolidation step to strip task detail instead of checking transfer (unmeasured)
- sources/repos/MineDojo__Voyager.md: the curriculum prompt bans tasks the critic cannot verify from player state, such as placing, building, planting and trading (unmeasured)

## History
- 2026-11-16 b28: created from DAEDALUS as a child of verbal-reflection-on-failure (adds self-made tasks and a turn-around gate in place of labelled tasks and an oracle)
- 2026-11-16 b28: rewrite-one-heuristic-per-failure (technique) attached; statement unchanged
- 2026-11-16 b28: bank-lesson-only-on-turnaround (technique) attached; statement unchanged
- 2026-11-16 b28: self-made-practice-memory-gains (evidence+) attached; statement unchanged
- 2026-11-16 b28: solver-traces-drive-heuristics (evidence+) attached; statement unchanged
- 2026-11-16 b28: merge-lessons-keep-exact-names (technique) attached; statement unchanged
- 2026-11-16 b28: novelty-by-tool-path-overlap (technique) attached; statement unchanged
- 2026-11-17 b95: hint-regret-task-curriculum (technique) attached from the Reef repo study; statement unchanged
- 2026-11-17 b99: refined with the Voyager repo study; statement unchanged
- 2026-11-17 b132: exploration-only-heuristics-below-no-memory and generated-tasks-ranked-models-like-test-set (evidence+) attached from the DAEDALUS repository; statement unchanged
- 2026-11-18 c: demoted to technique practice-on-self-made-tasks on verbal-reflection-on-failure: owner accepted in chat 2026-11-18 (consolidation, governing-level test)
