---
name: Memory adds and retires entries; it never rewrites them
aliases: [append-only store, "invalidate don't delete", no in-place rewrite]
kind: pattern
parent: null
theme: agent-memory
hubs:
  - {hub: derived-memory-drifts, role: primary}
relations:
  - {to: drop-stale-before-exposure, type: contrasts, why: keeping superseded facts in the store is fine only if they are filtered out before the agent reads them}
  - {to: capture-now-organize-later, type: supports, why: cheap capture is append-only; organizing comes later}
  - {to: deterministic-baseline-first, type: supports, why: "dedup is done by code, not a model (via deterministic-memory-validator)"}
---
New facts are added and linked to related old ones; old entries are marked invalid or removed whole, never edited in place. Repeated model rewriting can lose value even when fed perfect input, more on weaker models.

## Implementations
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 current code extracts add-only memories linked by ID; Mem0g marks clashing graph edges invalid instead of deleting
- bound: notes/items/arxiv-org-abs-2508-06433.md: Memp reflect overwrites a procedure in place after failure and slightly beats add-only policies (+0.7, single run, unchecked)
- notes/items/arxiv-org-abs-2605-06527.md: CUPMem marks items ACTIVE or STALE and archives, never deletes; adds UNKNOWN_CURRENT for an old value that is unsafe with no replacement yet
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse study: seven frameworks and five backbones rise then fall under repeated LLM consolidation; one-shot consolidation stays at ceiling, so the damage is the rewriting
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 rewrite backend merges the whole profile in one LLM call per step and trails full context (0.454 vs 0.503), though it beats RAG
- notes/items/gh-pydantic-pydantic-ai.md: message history is append-only: changed instructions are appended as delta parts, never re-rendered, which keeps the prompt cache intact (unmeasured)
- bound: notes/items/arxiv-org-abs-2510-04618.md: the authors say concise instructions win on HotPotQA and Game of 24, and an unbounded append-only playbook will crowd the prompt (unmeasured)
- +7 more like these: notes/items/arxiv-org-abs-2510-04618.md (ACE: playbook grown by deltas code merges; released curator only adds); notes/items/gh-ukgovernmentbeis-inspect-ai.md (score edits kept as history); notes/items/gh-balanov-uncut.md (append-only JSONL session); notes/items/gh-langfuse-langfuse.md (tombstone rows); notes/items/gh-ace-agent-ace.md; notes/items/gh-akitaonrails-ai-memory.md (zero-LLM aging, no hard delete); notes/items/arxiv-org-abs-2509-25140.md (ReasoningBank (append-only JSONL, no dedup or deletion; unbounded, unmeasured))
- +1 more from lanes b39-b42 (listed without their own line): notes/items/gh-mem0ai-mem0.md (v3 add-only, exact-text hash dedup; gains claimed)
- notes/items/gh-homy-xu-memtrace.md: MemTrace keeps immutable traces in an append-only store; a correction is a new trace with a supersedes link (unmeasured)
- notes/items/gh-langchain-ai-langmem.md: LangMem's memory manager compresses, patches and deletes memories with no provenance or tombstones (the case to avoid)
- notes/items/gh-getzep-graphiti.md: Graphiti gives each fact world-time valid and invalid dates, a system-time expiry and source episode ids; supersession sets fields and never deletes (unmeasured here)
- sources/repos/ANative-Lab__EvoAgentX.md: EvoAgentX lets a model choose add, update or delete per memory, falling back to add on an invalid reply; the add path passes no retrieved neighbours (the case to avoid, unmeasured)
- sources/repos/Balanov__uncut.md: session JSONL synced after every message; resume refuses a partial or invalid record
- bound: sources/repos/OpenHands__extensions.md: a weekly agent edits an instruction file in place, correcting, adding and deleting but leaving the rest and its wording alone, never rewriting it; no change is a normal outcome (unmeasured)
- sources/repos/Infini-AI-Lab__hermit.md: Hermit's briefing skill says a briefing tightened for its own sake loses old routes nobody chose to evict, so material is evicted to the store, not compressed (unmeasured)
- sources/repos/ace-agent__ace.md: ACE repo README argues for incremental delta updates over rewrites, since rewriting erodes details over time (context collapse); the shipped curator only adds bullets (unmeasured here)
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD's party memory is an append-only log per group; a new entry supersedes a wrong one, and a reader subagent distils the log into a brief of a few hundred tokens (unmeasured)
- sources/repos/getzep__graphiti.md: a contradicted edge gets invalid_at set to the new fact's valid_at and an expiry, never deleted; a candidate that starts later expires the incoming edge instead (unmeasured)
- sources/repos/illuin-tech__daedalus.md: the extractor rewrites the running memory in place, editing and dropping bullets, and is shown the agent's prompt so it does not restate it; not ablated against appending (the case to avoid)
- bound: sources/repos/langchain-ai__langmem.md: the docs recommend a single profile document updated in place when only the latest state matters, to avoid storing extraneous memories (unmeasured)
- sources/repos/mem0ai__mem0.md: a background consolidation pass marks a contradicted memory superseded and links it to the newer fact instead of deleting it; synthesized pattern memories link back to their sources (unmeasured)
- sources/repos/pepealonso95__TDAD.md: TDAD's agent instructions make the experiment log its memory: every change or benchmark run is appended as a new entry with config, hypothesis, command and results, never edited (unmeasured)
- sources/repos/suzgunmirac__dynamic-cheatsheet.md: the cumulative curator rewrites the whole cheatsheet from the question, the full answer and the old sheet; its prompt warns that anything not copied over is lost (the case to avoid)

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-15 b2: bounded with Memp; statement unchanged; one weak counterexample where in-place LLM rewrite did marginally better
- 2026-11-15 b2: refined with STALE; statement unchanged; a status-based store with a third state, unknown
- 2026-11-15 b2: corrected with the memory-collapse study; "nothing deleted" dropped because pruning whole entries helped (add plus delete beat append-only); the core is no in-place rewrite, now with controlled evidence; the Memp bound stays as the one weak counterexample
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; whole-profile rewriting loses to raw history
- 2026-11-16 s2: hub review v2 applied (signed off): hub derived-memory-drifts
- 2026-11-16 b14: refined with Pydantic AI; statement unchanged
- 2026-11-16 b18: forced-consolidation-scored-lower (evidence+) attached from DreamBench-SWE; statement unchanged
- 2026-11-16 b20: refined with UNCUT; statement unchanged
- 2026-11-16 b22: refined with Langfuse; statement unchanged
- 2026-11-16 b24: refined with Inspect AI (counted line); statement unchanged
- 2026-11-16 b29: refined with ACE (counted line and a bound; UNCUT and Langfuse lines moved into the count, no source dropped); statement unchanged; full-rewrite-context-collapsed, playbook-beat-prompt-optimizer (evidence+), delta-ops-merged-by-code and collapse-check-on-rewrite (technique) attached
- 2026-11-16 b31: refined with the ACE repo (counted line); statement unchanged
- 2026-11-16 b31: refined with ai-memory (counted line); statement unchanged
- 2026-11-16 b35: self-memory-scratchpad-below-retrieval (evidence+, within noise) attached from Agent Memory, Revisited; statement unchanged
- 2026-11-16 b40: refined with the mem0 repo (counted line); statement unchanged
- 2026-11-16 m-b39: restored 1 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b50: refined with ReasoningBank (counted line); statement unchanged
- 2026-11-16 b52: evidence attached from Skill Dreaming; statement unchanged
- 2026-11-16 b53: refined with MemTrace; statement unchanged
- 2026-11-17 b71: refined with LangMem; statement unchanged
- 2026-11-17 b71: refined with Graphiti; statement unchanged
- 2026-11-17 b86: refined with EvoAgentX's memory manager; statement unchanged
- 2026-11-17 b89: Implementations line from the uncut repo note
- 2026-11-17 b98: rewrite-memory-ops-to-append (technique) attached from the RAW-RAG repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands AGENTS.md maintainer; statement unchanged
- 2026-11-17 f-b96: refined with Hermit's compression-bias line (verifier b96, log 14041 and missed item 19), moved from learned-context-states-facts-not-advice; statement unchanged
- 2026-11-17 f-b101: OpenHands extensions line marked bound (verifier b101, log 14565): it corrects and deletes in place, which the statement says never to do; signed-off statement unchanged
- 2026-11-17 b110: refined with the ACE repo study; statement unchanged
- 2026-11-17 b117: refined with the BMAD-METHOD repo study; signed-off statement unchanged
- 2026-11-17 b127: refined; Implementations line from the Graphiti repo study; statement unchanged
- 2026-11-17 b132: refined with the STALE repository; statement unchanged
- 2026-11-17 b132: refined with the DAEDALUS repository; statement unchanged
- 2026-11-18 b137: refined with the langmem repo study; statement unchanged
- 2026-11-18 b137: bound from the langmem repo study; statement unchanged
- 2026-11-18 f-b132: icedreamc__STALE line removed (verifier b132, log 18211): the same CUPMem archive-not-delete design is listed twice
- 2026-11-18 b140: Implementations line from the Mem0 repo study; statement unchanged
- 2026-11-18 b148: Implementations line from the TDAD repo study; statement unchanged
- 2026-11-18 b158: Dynamic Cheatsheet whole-rewrite line added; statement unchanged
- 2026-11-18 f-b137: langchain-ai__langmem memory-manager line removed (verifier b137, log 18777): the same memory manager is already the case to avoid from the langmem note
- 2026-11-16 p: owner accepted proposal append-only-memory@f-b92; statement replaced
