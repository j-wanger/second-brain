---
name: Key memory to the step the agent is on
aliases: [subtask-level memory, phase-scoped lessons]
kind: pattern
parent: memory-index-retrieve-read
theme: agent-memory
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: memory-timing-schedule, type: overlaps, why: "shared: memory acts on a trigger; differs: here the trigger is the agent's step change and the key is the step, not the task"}
---
Applied to retrieval: key stored lessons to the kind of step the agent is on, such as analyze, reproduce, edit or verify, and fetch them at that step's start, not by whole-task similarity. Similar-looking tasks can need different steps.

## Implementations
- notes/items/arxiv-org-abs-2602-21611.md: the agent declares a phase and short objective at each phase change; lessons are filtered to that phase and the top-1 by description similarity is injected at the subtask start
- notes/items/gh-google-research-reasoning-bank.md: memory is keyed by embeddings of past task queries, not lesson content, and the single nearest task's items load at start; the note infers lessons about the wrong thing when tasks look alike but fail differently (the case to avoid, inferred)
- sources/repos/eyuansu62__agent-retrieval-bench.md: a code-retrieval benchmark labels relevant files by the workflow's next need, not query-file similarity: a failure trace shows a test while the needed file is the root-cause code (unmeasured)

## History
- 2026-11-16 b58: created from the subtask-level memory paper as a child of memory-index-retrieve-read; it adds the retrieval key (the current step) and timing (step start)
- 2026-11-16 b60: refined with the ReasoningBank repo study; statement unchanged
- 2026-11-17 b124: refined with the Agent Retrieval Bench repo study; statement unchanged
