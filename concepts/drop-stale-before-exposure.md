---
name: Remove superseded facts before the agent sees them
aliases: [conflict resolution, selective forgetting]
kind: principle
parent: memory-fit-for-use
theme: agent-memory
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: append-only-memory, type: contrasts, why: "an add-only store keeps stale facts, so they must be filtered at read time"}
  - {to: keep-loaded-context-small, type: supports, why: conflict failures grow with length (via long-context-degrades)}
---
Agents do not reliably let a newer fact override an older one, even with both in view, and least when the change is only implied. Stale memory can do worse than none; retire it before exposure or state which wins.

## Implementations

- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench FactConsolidation; all memory systems fail multi-hop updates
- notes/items/arxiv-org-abs-2602-16173.md: PAHF rewrites the nearest note when feedback changes a preference; without that, confident stale notes did worse than no memory
- notes/items/arxiv-org-abs-2604-20006.md: Memora: memory that keeps old facts without retiring them hurts more as the store grows; 64% of recommending errors were stale memory
- notes/items/arxiv-org-abs-2605-06527.md: STALE: old entry in the top 3 when new evidence arrives 60.5% of the time, yet 3.3% marked for update; CUPMem adjudicating on write lifts GPT-4o-mini 8.7% to 68.0%
- notes/items/forum-cursor-com-t-what-do-you-think-about-cursor-removing-the-codebase-indexing.md: a user reports agents grepping about 80 old session handoff files and pulling early decisions that contradict current rules; ignore rules and rule files did not stop it (the case to avoid)
- notes/items/agents-md.md: tools inject every instruction file on the path at session start; "nearest wins" rests on the model weighting later text, and nothing enforces it (inferred from docs, unmeasured)
- notes/items/arxiv-org-abs-2603-03456.md: repo text appealing to a trained value beat the system-prompt rule over a session, so contradicting text is deleted rather than overruled by a precedence note (the note's inference)
- notes/items/arxiv-org-abs-2608-20664.md: stale facts, over-scoped reviewer rules and flaky-test lessons carried across sessions on one repo hurt the agent, not only help it (unmeasured)
- notes/items/gh-cyrusagents-cyrus.md: Cyrus's root CLAUDE.md still describes procedures removed months earlier (the case to avoid, unmeasured)

- +1 more from lanes b39-b42 (listed without their own line): notes/items/gh-mem0ai-mem0.md (expiration dates hide stale facts at read, unmeasured)
- notes/items/arxiv-org-abs-2610-36188.md: Skill Dreaming: repository skills go stale as code changes; append-only learners and per-task retrieval build nothing that tracks the repo, so stale skills are superseded or marked in conflict
- notes/items/gh-homy-xu-memtrace.md: MemTrace names two failures after a context refresh, forgetting what is done and recalling evidence that no longer matches changed code (unmeasured)
- notes/items/arxiv-org-abs-2608-25202.md: keep archived change records out of the agent's working tree, since outdated intent distracts agents (unmeasured)
- notes/items/gh-xiaowu0162-longmemeval.md: the paper's time-aware results suggest dated memory entries matter for knowledge-update questions (the note's inference)
- sources/repos/Bande-a-Bonnot__Boucle-framework.md: Boucle's memory ranking keeps superseded and stale entries visible to the agent, down-weighted (x0.3 and x0.7) rather than retired (the case to avoid, unmeasured)
- sources/repos/Aider-AI__aider.md: aider keeps older copies of a file in context and labels the newest message the true contents, a label claiming precedence with both in view (the case to avoid, unmeasured)

- sources/repos/Homy-Xu__MemTrace.md: recalled traces are admitted only after a state check: the recorded repository state still matches and no later correction trace supersedes them; a nearby file or symbol is not evidence (unmeasured)
- sources/repos/OpenHands__extensions.md: a reused review conversation re-fetches mutable PR state before each verdict and ignores earlier findings or verdicts that state no longer supports (unmeasured)
- sources/repos/letta-ai__letta.md: the retired server repo's AGENTS.md tells coding agents not to infer current behaviour from it, and to stop rather than repair or benchmark integrations pointing at it (unmeasured)

## History
- 2026-11-15 b1: created from MemoryAgentBench
- 2026-11-15 b2: refined with PAHF; statement now says stale memory can be worse than none and allows replace as well as remove
- 2026-11-15 b2: refined with Memora; statement unchanged; harm from unretired facts grows with store age
- 2026-11-15 b2: refined with STALE; statement now says the failure holds with both facts in view and is worst for implied changes; the prompt-rule clause moved to evidence; propagate-invalidation placed as child
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: placed under new parent memory-fit-for-use (MemConflict); this concept is its dynamic case, where the newer fact is the valid one; statement unchanged
- 2026-11-16 s2: hub review v2 applied (signed off): hub stale-or-conflicting-facts
- 2026-11-16 b7: refined with the Cursor forum thread; statement unchanged; history-dominates-search-hits attached
- 2026-11-16 b10: refined with the AGENTS.md format note; statement unchanged
- 2026-11-16 b12: refined with the asymmetric goal drift study; statement unchanged
- 2026-11-16 b18: refined with DreamBench-SWE; statement unchanged
- 2026-11-16 b40: refined with the mem0 repo (overflow line); statement unchanged
- 2026-11-16 b40: refined with Osmani's agent-file audit post; this and the mem0 line folded into a count line (lint: keep 8); statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 b43: evidence attached from When Do Summaries Become Instructions?; statement unchanged
- 2026-11-16 b45: Implementations line from the Cyrus study
- 2026-11-16 f-b40: entry from addyosmani-com-blog-audit-your-agent-files removed (verifier b40, log 5857): the one case is a project's memory, not Osmani's; statement unchanged
- 2026-11-16 b52: stale-file-beat-code, noticed-conflict-still-followed-file and stale-file-drove-rewrites attached; statement unchanged
- 2026-11-16 b52: refined with Skill Dreaming; skill-merge-operations and skill-update-strategy-ablation attached; statement unchanged
- 2026-11-16 b53: refined with MemTrace; statement unchanged
- 2026-11-16 b56: refined with the spec-driven development study; statement unchanged
- 2026-11-16 f-b52: code-wins-sentence-fixed-stale-docs (evidence-) attached (verifier b52, log 7842); rewording proposed; statement unchanged pending sign-off
- 2026-11-17 b69: refined with the LongMemEval repo; statement unchanged
- 2026-11-17 b81: one-place-per-fact-edit-stale (technique) attached from the Agent Memory Repo spec; statement unchanged
- 2026-11-17 b81: factconsolidation-updates-fail (evidence+) attached from the MemoryAgentBench repo; statement unchanged
- 2026-11-17 f-b87: verifier b87 (log 13130): aider's 'trust this message as the true contents' line moved here as the case to avoid from the technique mark-latest-file-copy-authoritative, which kept stale copies in view; statement unchanged
- 2026-11-17 f-b89: verifier b89 (log 13297): Boucle line marked the case to avoid; its ranking keeps superseded entries in view, against retiring them before exposure; statement unchanged
- 2026-11-17 b95: refined, Implementations line from the MemTrace repo study; reject-recall-on-scope-mismatch (technique) attached
- 2026-11-17 b100: refined with the OpenShell repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands PR reviewer skill; statement unchanged
- 2026-11-17 f-b100: OpenShell watcher line removed (verifier b100, log 14444): the watcher retires its own outdated instructions, not a superseded fact in memory; now the idea check-own-instructions-current; signed-off statement unchanged
- 2026-11-17 b125: find-superseded-memory-by-old-preference (technique) attached from the PAHF repo study; statement unchanged
- 2026-11-17 b132: memory-systems-missed-implicit-staleness (evidence+) attached from the STALE repository; statement unchanged
- 2026-11-18 b138: Implementations line from the letta repo study; statement unchanged
- 2026-11-16 p: owner accepted proposal drop-stale-before-exposure@f-b52; statement replaced
