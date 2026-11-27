---
name: Decide at write time whether something is worth storing
aliases: [storage gating, personalized memory policy, long-horizon vs transient]
kind: pattern
parent: note-is-a-bet
theme: agent-memory
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: deterministic-baseline-first, type: supports, why: an LLM gate lost to no gate; a code rule is the cheaper first try}
  - {to: "ablation-ladder", type: "supports", why: "an optional comparison without the content filter, keeping protected admission and access checks, can show the gate's value"}
---
The bet is placed before writing: skip material unlikely to be needed again for this user (a one-off chat) so a fixed budget keeps what their ongoing work needs. A gate that guesses poorly does worse than storing everything.

## Implementations
- bound: notes/items/gh-nousresearch-hermes-agent.md: the review prompt pushes the model to write something most sessions, biasing memory toward volume (the note's judgment; the case to avoid)
- notes/items/arxiv-org-abs-2605-25535.md: PerMemBench wraps a memory system so write() returns early for sessions an LLM labels transient; greedy, context-window and project-note gates compared against an oracle
- notes/items/gh-letta-ai-letta-code.md: the reflection policy ranks corrections, then preferences, facts, contradictions and procedures, skips ephemeral detail, makes dates absolute, allows one skill change per run and commits nothing if nothing survives (prose only, unmeasured)
- notes/items/gh-letta-ai-letta.md: the reflection subagent keeps durable patterns, resolves contradictions at the source and drops one-off task state (unmeasured)
- notes/items/gh-hkuds-nanobot.md: facts enter long-term memory only if signal, novel, important and expected to persist two weeks, each tagged permanent, durable, ephemeral or correction (thresholds chosen, unmeasured)
- sources/repos/AgentMemoryRepo__agentmemoryrepo.md: the memory skill saves only what the user would otherwise repeat and skips what is cheap to rediscover or matters only for the current task (unmeasured)
- sources/repos/OpenHands__extensions.md: a repository memory skill saves only cross-task facts, never issue-specific fixes, and only the numbered items the user approves (unmeasured)
- sources/repos/TianyuCodings__S1-Arena.md: a benchmark scores the write decision (store this turn?) apart from the retrieve decision, with crowdworkers' choices as gold (unmeasured)
- +9 more like these: notes/items/gh-nousresearch-hermes-agent.md; sources/repos/anthropics__skills.md; sources/repos/gastownhall__beads.md; sources/repos/google-gemini__gemini-cli.md; sources/repos/letta-ai__letta-code.md; sources/repos/mandel-macaque__memento.md; sources/repos/rfa-rodrigo__SDD---Template.md; sources/repos/oraios__serena.md; sources/repos/thedotmack__claude-mem.md
- notes/items/gh-nousresearch-hermes-agent.md: the review prompt pushes the model to write something most sessions, biasing memory toward volume (the note's judgment; the case to avoid)
- sources/repos/anthropics__skills.md: prompt-audit.md's recency trap: one session's stumble kept as a permanent rule; before keeping a rule, ask whether it would have helped most recent sessions (unmeasured)
- sources/repos/gastownhall__beads.md: operational runs such as release checklists are created as ephemeral task records, kept out of sync and deleted wholesale once closed (unmeasured)
- sources/repos/google-gemini__gemini-cli.md: Auto Memory mines idle past sessions in the background, defaults to creating nothing unless the evidence is strong, and drafts patches to an inbox the user must approve (unmeasured)
- sources/repos/letta-ai__letta-code.md: repo study: the reflection prompt skips ephemeral detail (one-off task state, line numbers, exact errors, temporary paths), ranks mistakes and corrections first, and makes at most one skill change per run (unmeasured)
- sources/repos/mandel-macaque__memento.md: the session-summary skill drops dead-end attempts and personal data and keeps only context useful for understanding the code and its decisions (unmeasured)
- sources/repos/rfa-rodrigo__SDD---Template.md: the shared memory file is written only at archive time, entry by entry with the user's approval, under one test: does it hold for the next feature? (unmeasured)
- sources/repos/oraios__serena.md: the memory maintenance prompt admits only stable, non-obvious project conventions that avoid costly rediscovery, and rules out quick-read facts, generic knowledge, one-off task notes and volatile details (unmeasured)
- sources/repos/thedotmack__claude-mem.md: the mode-authoring guide requires at least one skip rule per recording mode, since a mode that records everything quickly becomes noise (unmeasured)

## History
- 2026-11-15 b3: created from PerMemBench as a child of note-is-a-bet (the bet made at write time rather than settled by outcomes)
- 2026-11-16 s2: hub review v2 applied (signed off): hub store-fills-with-the-wrong-things; statement replaced by the agreed text
- 2026-11-16 b30: admit-after-two-sightings (technique) attached from the always-loaded context curation paper; statement unchanged
- 2026-11-16 b31: refined with Letta Code; statement unchanged
- 2026-11-16 b31: refined with the Letta repo; statement unchanged
- 2026-11-16 b31: refined with Hermes Agent; statement unchanged
- 2026-11-16 b35: refined with Agent Memory, Revisited; statement unchanged
- 2026-11-16 f-b31: hermes-agent line's bound: prefix removed (verifier b31, log 4163): a prompt pushing writes most sessions is an instance of the failure this idea warns against, marked the case to avoid, not a limit; statement unchanged
- 2026-11-16 f-b35: Agent Memory, Revisited Implementations line removed (verifier b35, log 4730): it restated the audit stored as auto-memory-mostly-had-better-homes, now attached here as evidence+; statement unchanged
- 2026-11-16 b60: refined with nanobot; statement unchanged
- 2026-11-17 f-b86: refined with AgentMemoryRepo's write policy (verifier b86, missed, log 12958); statement unchanged
- 2026-11-17 b101: refined with the OpenHands agent-memory skill; statement unchanged
- 2026-11-17 b106: refined with the S1-Arena repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b127: refined; Implementations line from the beads repo study; statement unchanged
- 2026-11-17 b129: refined with the Gemini CLI repo study; statement unchanged
- 2026-11-18 b138: Implementations line from the Letta Code repo study; statement unchanged
- 2026-11-18 b152: refined with the SDD template repo study; statement unchanged
- 2026-11-18 f-b147: refined with the Serena repo study's memory write rule (verifier b147 missed item); statement unchanged
- 2026-11-18 b159: Implementations line from the claude-mem repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-27 evaluation closeout: relation why (to ablation-ladder) revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
