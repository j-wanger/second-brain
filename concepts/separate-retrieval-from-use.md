---
name: Score finding separately from using
aliases: [retrieval recall vs answer accuracy]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: unattributed-results, role: primary}
  - {hub: ground-truth-unknown, role: also}
relations:
  - {to: planted-ground-truth, type: borrows_from, why: needs known evidence locations to score recall exactly}
---
When information matters to a task, check as relevant whether the agent found it, received it, used it correctly and benefited. A citation or file-open event is a clue, not proof of use, and following remembered advice can harm.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval scores retrieval recall against labelled evidence sessions, then answer accuracy separately
- notes/items/arxiv-org-abs-2508-00031.md: GCC context reads are optional, so log whether CONTEXT was called; a run that never reads lacks the element
- notes/items/arxiv-org-abs-2603-23231.md: PERMA: RAG retrieves the closest fragments (best BERT-F1) yet scores worse on tasks than memory systems that build a coherent picture
- notes/items/arxiv-org-abs-2605-20926.md: MemConflict reports Hit@3 minus accuracy as an evidence-utilization gap and labels each miss retrieval or utilization
- bound: notes/items/arxiv-org-abs-2605-25535.md: PerMemBench judges a fact retained only if it shows in the top-10 similar entries, so a retrieval miss counts as forgetting (two failures mixed)
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0: oracle preference text barely beats real memory, so most of the gap is applying, not recalling; agents fall back to popular items
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap scores following a memory apart from the damage done, telling 'ignored' from 'followed and harmful'
- +15 more like these: notes/items/arxiv-org-abs-2611-01718.md (irrelevant, ignored or mixed use told apart); notes/items/arxiv-org-abs-2607-10113.md (use is not utility); notes/items/arxiv-org-abs-2512-13564.md, notes/items/arxiv-org-abs-2604-14004.md, notes/items/arxiv-org-abs-2607-27080.md (read vs adopted: 76.1% vs 53.7%); notes/items/gh-earendil-works-pi.md (read event log, proposed); notes/items/gh-agentskills-agentskills.md (log whether a skill was read, unmeasured); notes/items/anthropic-com-engineering-equipping-agents-for-the-real-world-with-agent-skills.md; notes/items/arxiv-org-abs-2608-14036.md (opened items diagnostic, unmeasured); notes/items/arxiv-org-abs-2606-11543.md (skill touches by run third); notes/items/arxiv-org-abs-2610-36114.md (delivery loss); notes/items/gh-akitaonrails-ai-memory.md (retrieval-only evals; avoid); notes/items/gh-anthropics-skills.md (fetch log); notes/items/arxiv-org-abs-2606-00510.md (SR@Invoke vs SR@Skip); notes/items/gh-basicmachines-co-basic-memory.md (retrieval or answerer miss per failure)
- notes/items/arxiv-org-abs-2611-03223.md: attribute each post-compaction violation to its source: the agent breaks the rule anyway, compaction deleted or weakened it, or it survived and was ignored; each needs a different fix
- notes/items/arxiv-org-abs-2607-17598.md: one harness's null was explained only by reading trajectories; log which on-request files each run opened, since a null from never-opened material differs from one from used material (inferred)
- notes/items/gh-xiaowu0162-longmemeval.md: the LongMemEval repo scores recall_any@k, recall_all@k and NDCG@k against planted evidence ids deterministically, apart from the judged answer; abstention questions are skipped for retrieval
- notes/items/arxiv-org-abs-2602-05892.md: ContextBench scores retrieved code regions against expert gold context apart from Pass@k, since an agent can pass by trial and error or fail despite reading the right code
- sources/repos/EuniAI__ContextBench.md: the repo scores context an agent viewed per step and declared as used against human-annotated gold context, beside end-to-end Pass@1
- sources/repos/JinyiHan99__Skill-Use-Bench.md: a rubric rule fails any partial read of the skill file (offset or limit, head, tail, sed or awk ranges), so the whole body must reach context (unmeasured)
- bound: sources/repos/benchflow-ai__skillsbench.md: skill use counts from the trace only where skills load through a tool call; a harness injecting them as user-role text, with implicit triggers logged elsewhere, makes trace counts undercount (unmeasured)
- sources/repos/garrytan__gbrain.md: a postmortem rule: prove a memory research claim with a small matched end-to-end comparison first, scoring construction, retrieval and final answer apart, since a gain in one does not carry to the next (unmeasured)
- sources/repos/hamelsmu__evals-skills.md: the evaluate-rag skill measures retrieval and generation separately and tunes first-pass retrieval for recall, since an LLM can ignore noise but cannot generate from missing content (unmeasured)
- sources/repos/kenn-io__agentsview.md: agentsview logs each memory query's ranked and packed entries and a miss reason, and does not treat exposure as proof that an answer used the entry (unmeasured)
- sources/repos/langchain-ai__skills-benchmarks.md: a validator fails the run if the reference file the skill routes to for that framework never appears among the files the agent read (unmeasured)
- sources/repos/langchain-ai__skills-benchmarks.md: treatments vary packaging, 30 split skills against 10 merged over the same material, and language-suffixed names, to see if names steer the agent to the right variant (unmeasured, no results shipped)
- sources/repos/strictdoc-project__strictdoc.md: AGENTS.md demands a compliance statement as the first output and each skill prints an activation line, so whether instructions were loaded is visible (unmeasured)
- sources/repos/langchain-ai__skills-benchmarks.md: a record-only validator logs whether the agent used the skill's bundled CLI or wrote the code from scratch, without failing the run (unmeasured)

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b2: refined with GCC; statement unchanged; adds the on-request case: an exposure the agent never calls must be logged or the result is uninterpretable
- 2026-11-15 b2: refined with the memory survey (trustworthy-memory traceability); statement unchanged
- 2026-11-15 b2: refined with PERMA; statement unchanged; retrieval fidelity and task success came apart across systems, not only within one
- 2026-11-15 b2: refined with Memory Transfer Learning; statement unchanged; agent-declared use as a cheap trace
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: refined with MemConflict; statement unchanged; a per-miss label for the two failure kinds
- 2026-11-15 b3: refined with PerMemBench; statement unchanged; the same split applies to auditing storage versus retrieval
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; an oracle arm locates the failure in use
- 2026-11-15 b3: refined with the Compliance Trap; statement unchanged
- 2026-11-15 b3: refined with MemSecBench; statement unchanged
- 2026-11-15 b3: implementations compacted to the 8 most distinct; three trace-style entries counted
- 2026-11-16 s2: hub review v2 applied (signed off): hub unattributed-results, also ground-truth-unknown
- 2026-11-16 b6: retrospective-adaptation study; statement unchanged; encountered-loaded-consulted-recurred and self-written-lessons-rarely-change-behavior attached
- 2026-11-16 b7: refined with pi; statement unchanged
- 2026-11-16 b9: workspace-held-missing-information (evidence+) attached from Req2Test-Bench; statement unchanged
- 2026-11-16 b10: Agent Skills spec: implementation or technique added; statement unchanged
- 2026-11-16 b10: refined with Anthropic's Agent Skills post; statement unchanged
- 2026-11-16 b11: refined with the agent-skills study; statement unchanged
- 2026-11-16 b12: constraints-recalled-yet-broken (evidence+) and forked-recall-probe (technique) attached from DriftBench; statement unchanged
- 2026-11-16 b18: refined with the act-context study; statement unchanged
- 2026-11-16 b18: unlogged-firing-left-probe-inconclusive (evidence+) and log-whether-policy-fired (technique) attached from Harness or Model?; statement unchanged
- 2026-11-16 b18: first-broken-stage-labeler (technique) attached from VibeMemBench; statement unchanged
- 2026-11-16 b18: act-marker-split (technique) attached from Self-HPO; statement unchanged
- 2026-11-16 f-b17: refined with SkillJuror (counted line), moved from absent-available-told-arms (verifier b17: a per-trial open log, not the three exposure arms); statement unchanged
- 2026-11-16 f-b17: other Implementations glosses shortened for room (some detail cut); statement unchanged
- 2026-11-16 b19: refined with the tool-output delivery-loss paper (counted line; tail glosses shortened for room); delivery-loss findings and store-produced-and-delivered attached; statement unchanged
- 2026-11-16 f-b18: act-context study counted line removed (verifier b18: oracle edit locations are the oracle-arm technique, now a Sources line there); statement unchanged
- 2026-11-16 f-b19: procedure-masked-truncation changed from evidence- to evidence+ (verifier b19: an outcome-only check hid a delivery loss); statement unchanged
- 2026-11-16 b23: exposure-status-per-change (technique) attached from Gear; statement unchanged
- 2026-11-16 b24: see-and-use-rubric-on-discordant-pairs (technique) attached from Docent; statement unchanged
- 2026-11-16 b24: discovery-not-repair-limits-bug-finding (evidence+) attached from SWEeper-Bench; statement unchanged
- 2026-11-16 b25: file-selection-outweighed-the-fix (evidence+) attached from TDD-Bench Verified; statement unchanged
- 2026-11-16 b30: skill-load-rate-falls-with-noise (evidence+) attached from the skills-in-the-wild benchmark; statement unchanged
- 2026-11-16 b30: refined with the skill-library lifecycle survey (counted line); statement unchanged
- 2026-11-16 b30: agents-never-touch-gold-files (evidence+) attached from Agent Retrieval Bench; statement unchanged
- 2026-11-16 b30: refined with MemUse (counted line); record-at-model-api-boundary, acted-on-needs-specific-content (technique) and delivered-memory-rarely-acted-on (evidence+) attached; statement unchanged
- 2026-11-16 b30: skill-wording-little-effect (evidence+) and cross-pointer-with-content (technique) attached from LangChain's Evaluating Skills; statement unchanged
- 2026-11-16 b31: refined with ai-memory (counted line; agentskills gloss shortened for room, wording only); statement unchanged
- 2026-11-16 b31: refined with anthropics/skills (counted line; one older gloss shortened for room, wording only); statement unchanged
- 2026-11-16 b31: retrieval-or-answerer-miss (technique) attached from Basic Memory; statement unchanged
- 2026-11-16 b32: probe-text-then-check-behaviour (technique) attached from agent-context-lab; statement unchanged
- 2026-11-16 f-b30: Skill or Skip counted entry added for the SR@Invoke/SR@Skip split, moved from absent-available-told-arms (verifier b30, log 3828); statement unchanged
- 2026-11-16 f-b30: three counted-entry glosses shortened for room (wording only); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 f-b31: agentskills and 2611-01718 counted-entry glosses restored (verifier b31, logs 4071 and 4075: the b31 refines cut another source's claim for room); GCC, Compliance Trap and MemConflict lines reworded shorter, content kept; statement unchanged
- 2026-11-16 f-b31: refined with Basic Memory (counted line), moved from the dropped technique retrieval-or-answerer-miss (verifier b31, log 4087: an instance moved into evidence for room); statement unchanged
- 2026-11-16 b39: score-pool-and-delivered-apart (technique) attached from the Kodus recall post; statement unchanged
- 2026-11-16 b51: decisive-errors-mostly-epistemic and signals-seen-alike-acted-on-unlike (evidence+) attached from Failure as a Process; statement unchanged
- 2026-11-16 b54: failures-after-reaching-the-code,stage-from-trace-against-patch,unsurviving-edit-count attached from TRAJEVAL; statement unchanged
- 2026-11-16 b59: refined with ARCBench; statement unchanged
- 2026-11-16 b63: refined with the progressive-disclosure paper; statement unchanged
- 2026-11-16 b63: suggested-files-rarely-opened (evidence+) attached from GitHub's Copilot memory post; statement unchanged
- 2026-11-16 b64: memory-systems-differ-in-coverage (evidence+) and coverage-utilization-split (technique) attached from the RAW-RAG paper note; statement unchanged
- 2026-11-17 b69: refined with the LongMemEval repo; statement unchanged
- 2026-11-17 f-b63: suggested-files-rarely-opened detached (verifier b63, log 9860): project measurement, moved to consumption; statement unchanged
- 2026-11-17 b74: failed-runs-still-touched-gold-file attached as evidence+ from the trajectory study (2511.00197); statement unchanged
- 2026-11-17 b80: refined with ContextBench; statement unchanged
- 2026-11-17 b81: oracle-shortlist-splits-retrieval-from-confusion (technique), confusion-gap-with-right-tool-present and cited-tool-selection-drops (evidence+) attached from the enterprise tool-routing paper; statement unchanged
- 2026-11-17 b81: activation-code-proves-read (technique) attached from the progressive-disclosure skills report; statement unchanged
- 2026-11-17 b81: files-and-ranges-graded-by-f1 (technique) attached from Cognition's SWE-grep post; statement unchanged
- 2026-11-17 b92: refined with the ContextBench repo study; statement unchanged
- 2026-11-17 b96: refined with the Skill-Use-Bench repo; statement unchanged
- 2026-11-17 b98: memory-step-transition-audit (technique) attached from the RAW-RAG repo study; statement unchanged
- 2026-11-17 b98: attribute-answer-by-context-ablation (technique) attached from the ContextCite repo study; statement unchanged
- 2026-11-17 f-b92: ContextBench repository line removed (verifier b92, log 13684): the b80 paper line already records the same benchmark design; statement unchanged
- 2026-11-17 b116: recall-leader-lost-on-answers (evidence+) attached from the Basic Memory repo note; statement unchanged
- 2026-11-17 b116: synthetic-queries-per-passage (technique) attached from the BEIR repo note; statement unchanged
- 2026-11-17 b116: refined from the SkillsBench repo note; statement unchanged
- 2026-11-17 f-b117: per-attempt-canary-skill-load dropped as a duplicate of activation-code-proves-read (verifier b117); statement unchanged
- 2026-11-17 b126: refined; Implementations line from the gbrain repo study
- 2026-11-17 b130: refined with the evals-skills repo study; statement unchanged
- 2026-11-17 b133: skill-discovered-vs-invoked (technique) attached from the config-drift-checker repo study; statement unchanged
- 2026-11-17 b134: refined with the agentsview repo study; statement unchanged
- 2026-11-18 b137: refined with the skills-benchmarks repo study (reference read check); statement unchanged
- 2026-11-18 b137: refined with the skills-benchmarks repo study (packaging arms); statement unchanged
- 2026-11-18 b155: retrieval-metrics-rose-reward-barely-moved (evidence+) attached from the engineering-reliable-coding-agents repo study; statement unchanged
- 2026-11-18 b158: StrictDoc check-in line added; statement unchanged
- 2026-11-18 f-b137: Implementations line from the skills-benchmarks repo study (verifier b137, log 18827), moved from plant-convention-classify-by-code
- 2026-11-23 b177: reader-wrong-with-complete-evidence (evidence+) attached from gbrain; statement unchanged
- 2026-11-27 p: owner accepted proposal separate-retrieval-from-use@evaluation-walkthrough-2026-11-27; statement replaced
