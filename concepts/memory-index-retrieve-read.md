---
name: "Memory is index, retrieve, read"
aliases: [memory design control points]
kind: process
parent: null
theme: agent-memory
io: {input: history, operation: "form/index (value granularity, key), evolve (consolidate, update, forget), retrieve (timing, query, strategy), read (reading strategy), govern (validate, audit, roll back)", output: answer}
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: raw-value-summary-key, type: supports, why: value and key are two of its control points}
  - {to: reading-is-a-stage, type: supports, why: reading strategy is one of its control points (via note-per-item-before-answer)}
---
Any memory system splits into a few operations: form (what unit, what key), evolve (consolidate, update, forget), retrieve (what query, when), read, and govern (validate, audit, roll back). Placing designs on these makes them comparable.

## Implementations
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 memory interface is two calls, update() between tasks and read(query) injected at task start, so backends swap under one switch
- notes/items/arxiv-org-abs-2602-08316.md: SWE Context Bench varies form (full trajectory or a 217-token summary) and selection (oracle, retrieved, absent) as independent axes
- notes/items/gh-tigerless-labs-agent-memory.md: one markdown-per-memory runtime with a rebuildable FTS5 index reports 52.9% on bounded LongMemEval-S against 5.8% with no memory (README claim, unverified; whole system, no split of its operations)
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval framework places nine memory systems on these four control points
- notes/items/arxiv-org-abs-2512-13564.md: memory survey formalizes formation, evolution (consolidate, update, forget) and retrieval operators over a token-level store
- notes/items/arxiv-org-abs-2606-30306.md: always-on agents survey adds validate, audit and rollback to the lifecycle and six per-item axes (authority, scope, mutability, provenance, recoverability, actionability)
- notes/items/gh-basicmachines-co-basic-memory.md: the unit of form is a one-line observation, '- [category] text #tag (context)', plus typed relation lines between notes, found by syntax (unmeasured)
- notes/items/arxiv-org-abs-2610-27377.md: REM treats experience memory as control: stored form, recall timing and eviction are separate decisions, each ablated on end-task resolution rather than retrieval accuracy
- +10 more like these: notes/items/gh-xiaowu0162-longmemeval.md; notes/items/arxiv-org-abs-2604-03515.md; notes/items/gh-agentmemoryrepo-agentmemoryrepo.md; sources/repos/AgentMemoryRepo__agentmemoryrepo.md; sources/repos/DylanZSZ__Memory-Collapse-Eval.md; sources/repos/Piebald-AI__claude-code-system-prompts.md; sources/repos/PrimeFoldTools__Andon.md; sources/repos/anthropics__skills.md; sources/repos/bmad-code-org__BMAD-METHOD.md; sources/repos/tigerless-labs__agent-memory.md
- notes/items/gh-xiaowu0162-longmemeval.md: the repo splits a memory system into indexing, retrieval and reading and tests design choices per stage (index expansion, time-aware pruning, chain-of-note)
- notes/items/arxiv-org-abs-2604-03515.md: scaffold memory ranges from none, static instruction files, model-written rules and a full SQLite session store to a background extract-then-consolidate pipeline with usage ranking and stale pruning
- notes/items/gh-agentmemoryrepo-agentmemoryrepo.md: describes a periodic 'Dreaming' agent to add patterns and merge duplicates and contradictions, an evolve step, but ships none and gives no rule for resolving contradictions (unmeasured)
- sources/repos/AgentMemoryRepo__agentmemoryrepo.md: second note; the periodic Dreaming agent is described, adding patterns and merging duplicates, outdated entries and contradictions by checking sources (unmeasured)
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: a reliable memory, the authors infer, needs value-sensitive conflict detection, write-time curation, replace or retire updates, bounded dedup and backups together; each tested design had one or two (inferred)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: retrieval is a side model choosing up to 5 memory files from names and descriptions only, keeping only those certain to help and matching what the question is about, not keyword overlap (unmeasured)
- sources/repos/PrimeFoldTools__Andon.md: an advisory check flags the memory index past 200 lines or 25000 bytes for a steward role that merges duplicates, fixes stale dates and prunes dead pointers (unmeasured)
- sources/repos/anthropics__skills.md: managed-agents-memory.md: memory is a mounted directory edited with ordinary file tools; every mutation is an immutable version for audit and rollback, with preconditions for concurrent writers (unmeasured)
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD memory agents form one-subject files, keep handed-over material raw and distil it, replace standing sections rather than append, and evolve by periodic tending (merge duplicates, update contradicted files), deleting nothing for age (unmeasured)
- sources/repos/tigerless-labs__agent-memory.md: repo study README: 127/240 = 52.9% on bounded LongMemEval-S against 86/240 for a competitor and 7/120 with no memory (whole-system, unattributed, protocol not in git)

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b2: refined with the memory survey; widened to add an evolve step (update and forget), which LongMemEval's map leaves out; aliases kept
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; a minimal two-call interface (evolve, read) for comparing backends
- 2026-11-15 b3: refined with the always-on agents survey; widened with a govern step (validate, audit, roll back), the least-studied part
- 2026-11-16 s2: hub review v2 applied (signed off): hub memory-recall-misses
- 2026-11-16 b30: library-transition-operators (technique) attached from the skill-library lifecycle survey; statement unchanged
- 2026-11-16 b31: refined with Basic Memory; statement unchanged
- 2026-11-16 b40: write-back-queries-and-evidence (technique) attached from Memory Tax; statement unchanged
- 2026-11-16 b50: refined with SWE Context Bench; statement unchanged
- 2026-11-16 b59: refined with REM; statement unchanged
- 2026-11-17 b69: refined with the LongMemEval repo; statement unchanged
- 2026-11-17 f-fix-b63: longmemeval-memory-runtime-52-9 detached and dropped; its number kept as an unverified Implementations line (verifier fix-b63, log 10352); statement unchanged
- 2026-11-17 b72: refined with MemGovern; statement unchanged
- 2026-11-17 f-b72: verifier b72 (log 11181): MemGovern search-then-read line moved to recall-paths-then-read-at-depth, the technique that states it
- 2026-11-17 b80: refined with the scaffold taxonomy; statement unchanged
- 2026-11-17 b81: refined with the Agent Memory Repo spec; statement unchanged
- 2026-11-17 b86: refined with a second AgentMemoryRepo note; statement unchanged
- 2026-11-17 b92: refined with the Memory-Collapse-Eval repo study; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b102: refined with the Andon repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b117: refined with the BMAD-METHOD repo study; statement unchanged
- 2026-11-17 b125: expand-memory-keys-and-queries (technique) attached from the PAHF repo study; statement unchanged
- 2026-11-17 b127: extracted-facts-stand-alone (technique) attached from the Graphiti repo study; statement unchanged
- 2026-11-18 b159: Implementations line from the agent-memory repo study; statement unchanged
- 2026-11-18 f-b159: verifier b159 (log 21237): the cross-host clause removed from the agent-memory repo line (the LongMemEval-S result stays): a shared store across hosts is not a recall score about decomposing memory operations; it is now the finding one-memory-store-shared-across-three-hosts on the new idea memory-store-outlives-the-harness; statement unchanged
- 2026-11-18 c: dedupe-memory-at-write demoted to technique dedupe-memory-at-write, attached here ('Applied to consolidation: check for a near-duplicate when a memory is saved, and hand the merge decision to the agent's own model' is a specific way to run memory-index-retrieve-read's 'evolve (consolidate...)' operation.)
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
