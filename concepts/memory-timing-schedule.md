---
name: When memory is used is a design choice of its own
aliases: [retrieval timing, exposure time, null retrieval]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: keep-loaded-context-small, type: overlaps, why: "shared: preload vs fetch on request; differs: this is the whole schedule axis, including never and on a trigger"}
  - {to: memory-index-retrieve-read, type: supports, why: timing is a choice at each operation}
  - {to: retrieve-by-current-step, type: overlaps, why: "shared: memory acts on a trigger; differs: that idea also sets the key, the current step"}
---
Memory can act never, once at task start, on a trigger, on the agent's request, or every step. That schedule is its own choice; short- and long-term memory are just different schedules.

## Implementations

- notes/items/arxiv-org-abs-2512-13564.md: memory survey section 2.2 derives short vs long term from when formation, evolution and retrieval run, naming null and t=0 retrieval
- notes/items/arxiv-org-abs-2604-04759.md: OpenClaw: one checklist text, loaded at start vs installed for on-request use, gave a 7x difference in effect
- notes/items/arxiv-org-abs-2606-04329.md: MPBench: an agent injecting all memory at start was far more exploitable than one that retrieves on request; timing raises effect for good and bad content alike
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap holds memory text fixed and varies only schedule (step 1, every step, from step 3); schedule changed harm, placement in the prompt did not
- notes/items/gh-earendil-works-pi.md: pi exposes schedules as hooks: before every model call, mid-run, after the run or at the next turn (unmeasured)
- notes/items/code-claude-com-docs-en-scheduled-tasks.md: a recurring instruction file is delivered in full on first delivery, after any edit and after a compaction, and as a one-line pointer otherwise (read from the binary, undocumented)
- notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md: before the agent starts, code runs fetch tools over links in the request to pre-load context (unmeasured)
- notes/items/gh-balanov-uncut.md: never compacting is a schedule
- +9 more like these: notes/items/arxiv-org-abs-2608-14036.md (form confounded with timing); notes/items/gh-controllablemodel-swe-skills-bench.md (skill forced at start only); notes/items/arxiv-org-abs-2605-23657.md (leaderboard scores only the told arm, the case to avoid); notes/items/gh-garrytan-g-harness-evals.md (every turn differs from at start, unmeasured); notes/items/gh-illuin-tech-daedalus.md; notes/items/docs-claude-com-en-docs-claude-code-memory.md; notes/items/gh-basicmachines-co-basic-memory.md; notes/items/gh-letta-ai-letta-code.md; notes/items/gh-adamtornhill-code-maat.md
- notes/items/arxiv-org-abs-2611-00314.md: feedback an agent must poll for is likely read too late; deliver it by the harness after each edit or test run instead (inferred, untested)
- notes/items/arxiv-org-abs-2403-10059.md: Repoformer decides per completion whether to fetch cross-file context instead of always fetching; the gain is cost and latency, not quality
- notes/items/openai-com-index-better-prompt-caching-for-gpt-6.md: context injected at start changes the prefix, while context exposed on request or after an event is appended and keeps the shared prefix, so the schedule has a cost side (inferred)
- sources/repos/Balanov__uncut.md: UNCUT resends the full history on every call and returns untruncated output, so overflow shows as a provider error (every step, no management)
- sources/repos/aaif-goose__goose.md: persistent instructions injected every turn are claimed to resist being forgotten and to beat system-prompt instructions for critical guardrails (unmeasured)
- sources/repos/garrytan__gbrain.md: retrieval placed at session start, after compaction and on a heartbeat with token-budgeted packs; per-message retrieval beyond entity cards called slower than it is useful (observed shape, unmeasured)
- sources/repos/getzep__graphiti.md: rules shipped for MCP clients tell the agent to search memory before every task and save preferences, procedures and facts at once, adding only what changed (unmeasured)
- sources/repos/hexuan21__MemoryTax.md: construction timing: ahead-of-time memory processes everything for unknown queries and grows costly, just-in-time waits for the query, and a middle path predicts demand from past access (unmeasured)
- sources/repos/letta-ai__letta-code.md: the agent is told a memory edit acts only on the next prompt compile, never in the current turn, so it writes for its future self and acts on its decision now (unmeasured)
- sources/repos/rfa-rodrigo__SDD---Template.md: each workflow skill's description says it fires only when the user invokes it, never because the topic came up, against skill-writing tools that favour aggressive triggers (unmeasured)
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: session recovery keeps a short pipeline status block in project instructions, re-injected by a hook every 30 tool calls, with a pre-compaction reminder to save state (unmeasured)
- sources/repos/yunjeongiya__claude-code-workflow-kit.md: a prompt-submit hook injects the same one-line feature-tracking reminder on every user prompt, rather than relying on the instruction file being remembered (unmeasured)

## History
- 2026-11-15 b2: created from the memory survey, partial overlap with small-always-loaded-layer
- 2026-11-15 b2: refined with the OpenClaw paper; statement unchanged; first measured case where timing alone, same content, changes the effect
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: refined with MPBench; statement unchanged; the timing that strengthens a good checklist also strengthens a poisoned entry
- 2026-11-15 b3: refined with the Compliance Trap; statement unchanged; first controlled evidence that schedule, not placement, changes harm; memory-on-retry placed as child
- 2026-11-16 s2: hub review v2 applied (signed off): hub memory-recall-misses
- 2026-11-16 b7: refined with pi; statement unchanged
- 2026-11-16 b7: refined with the scheduled-tasks docs; statement unchanged; after-compaction as a trigger
- 2026-11-16 b7: refined with Stripe's Minions posts; statement unchanged
- 2026-11-16 b8: refined with SWE-Skills-Bench; statement unchanged
- 2026-11-16 b8: refined with OpenSkillEval; statement unchanged
- 2026-11-16 b9: refined with g-harness-evals; statement unchanged; rule-placement-compliance attached
- 2026-11-16 b11: refined with the agent-skills study (form and timing confounded); statement unchanged
- 2026-11-16 b18: memory-helps-only-with-headroom (evidence+) attached from VibeMemBench; statement unchanged
- 2026-11-16 b20: refined with UNCUT; statement unchanged
- 2026-11-16 b28: refined with DAEDALUS (counted line); statement unchanged
- 2026-11-16 b30: skill-gain-falls-with-realistic-access (evidence+) attached from the skills-in-the-wild benchmark; statement unchanged
- 2026-11-16 b30: no-skills-beat-skills-untrained and trained-selective-invocation (evidence+) attached from Skill or Skip; statement unchanged
- 2026-11-16 b30: always-on-memory-restated (evidence+) attached from MemUse; statement unchanged
- 2026-11-16 b31: refined with the Claude Code memory docs (counted line); statement unchanged; on-file-touch as a trigger
- 2026-11-16 b31: auto-claimed-handoff-hit-wrong-session (evidence+) attached from ai-memory; statement unchanged
- 2026-11-16 b31: refined with Basic Memory (counted line); statement unchanged
- 2026-11-16 b31: recovery-note-after-compaction (technique) attached from Gas Town; statement unchanged
- 2026-11-16 b31: refined with Letta Code (counted line: reflection off, every 25 steps or on compaction; one older gloss shortened for room, wording only); statement unchanged
- 2026-11-16 b31: counter-triggered-memory-review (technique) attached from Hermes Agent; statement unchanged
- 2026-11-16 b35: refined with the Code Maat repo (counted line, path only for room); statement unchanged
- 2026-11-16 f-b31: scheduled-tasks line gets back '(read from the binary, undocumented)' (verifier b31, log 4141: the b31 refine cut another source's provenance for room); MPBench line one word shorter, content kept; statement unchanged
- 2026-11-16 f-m-b35: Stripe entry unfolded back to its full line, code (not the agent) runs the fetch (verifier m-b35, unlogged change in the m-b35 commit); UNCUT entry written out as a full line with its gloss unchanged so the counted line sits past the first 8; count +11 to +9; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 b44: reinject-rules-by-context-depth (technique) attached from Claude Code issue 89733; statement unchanged
- 2026-11-16 f-m-b39: count line header restored to "+9 more like these" (verifier m-b39, log 6133): no lane b39-b42 added to it, so nothing was merged; statement unchanged
- 2026-11-16 b52: refined with ParallACT; peer-messages-read-too-late attached; statement unchanged
- 2026-11-16 b58: refined with Repoformer; retrieval-need techniques and findings attached; statement unchanged
- 2026-11-16 b58: overlaps relation to retrieve-by-current-step added; statement unchanged
- 2026-11-16 b66: refined with OpenAI's GPT-6 prompt caching guide; statement unchanged
- 2026-11-17 b74: overlaps relation added to tool-exposure-timing (new, from debug-gym); statement unchanged
- 2026-11-17 b74: self-requested-help-beat-pushed attached as evidence+ from SWE-Protege; statement unchanged
- 2026-11-17 f-b74: verifier b74 (logs 11368, 11369): overlaps relation to tool-exposure-timing removed, now its child; delayed-debugger-never-worse and early-debugger-hurt-late-helped attached as evidence+; statement unchanged
- 2026-11-17 b89: Implementations line from the uncut repo note
- 2026-11-17 b109: refined with the goose repo study; statement unchanged
- 2026-11-17 b120: task-list-summary-before-each-call (technique) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 b126: refined; Implementations line from the gbrain repo study
- 2026-11-17 b127: refined; Implementations line from the Graphiti repo study; statement unchanged
- 2026-11-17 b131: Implementations line from the Memory Tax repo study
- 2026-11-17 b132: due-ness-ranked-card-showed-more-key-nodes (evidence+) attached from the dsh-soul repository note; statement unchanged
- 2026-11-17 b132: child give-small-lesson-set-whole-at-start created from the DAEDALUS repository; statement unchanged
- 2026-11-18 b138: Implementations line from the Letta Code repo study; statement unchanged
- 2026-11-18 f-b131: hexuan21__MemoryTax line moved to precompute-before-the-question (verifier b131, log 18111): building memory ahead of time is precomputing before the question, and its stated cost for unknown queries bounds this idea; memory-timing-schedule is about when memory is retrieved or injected
- 2026-11-18 b152: refined with the SDD template repo study; statement unchanged
- 2026-11-18 b153: Implementations line from the InteractiveSWEAgents repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20440): the keyword-triggered guidance files are what the technique inject-guidance-on-prompt-keywords states; sani903__InteractiveSWEAgents line moved there as a Sources line; statement unchanged
- 2026-11-18 b163: refined with a second ARIS repo study; statement unchanged
- 2026-11-18 b165: Implementations line from the claude-code-workflow-kit repo study; statement unchanged
- 2026-11-18 c: give-small-lesson-set-whole-at-start demoted to technique give-small-lesson-set-whole-at-start, attached here (Fails (4): 'load it whole at task start rather than retrieving top matches each turn' picks one schedule ('once at task start') from the choice memory-timing-schedule decides.)
- 2026-11-18 f-assess: restatement-and-monitor-barely-help (evidence-) attached (assessment item 6): checkpoint restatement left violations unchanged for Gemini Pro and Llama; statement unchanged
