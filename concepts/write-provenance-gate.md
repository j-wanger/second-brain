---
name: Tag every memory write with its source and gate on it
aliases: [source provenance, trusted-source writes, source-aware retrieval]
kind: pattern
parent: null
theme: agent-memory
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
  - {hub: store-fills-with-the-wrong-things, role: also}
relations:
  - {to: agent-writable-state-is-attack-surface, type: supports, why: closes write paths from untrusted sources}
  - {to: deterministic-baseline-first, type: overlaps, why: "shared: a code check at the write boundary; differs: this checks where the content came from, and demotes untrusted entries at retrieval too (via deterministic-memory-validator)"}
  - {to: derived-knowledge-checkable-against-origin, type: supports, why: the source field is the pointer back to the origin}
  - {to: content-keeps-its-trust-tier, type: overlaps, why: "shared: content is handled by where it came from; differs: this gates memory writes and retrieval, that one places content in prompt channels by tier"}
  - {to: record-actor-of-every-action, type: overlaps, why: "shared: each change carries where it came from; differs: there the actor kind of every action on shared state is recorded before any policy reads it"}
---
Record where each memory entry came from. Accept writes only from trusted sources (the owner, graded outcomes), or label the rest on every read; keep untrusted text out of compaction summaries, and rank untrusted entries lower at retrieval.

## Implementations
- notes/items/arxiv-org-abs-2606-30306.md: AOEP-v0 event log carries a provenance tier and permission epoch per operation; the survey names provenance preservation an invariant
- sources/repos/mem0ai__mem0.md: the default extractor writes facts from assistant messages (recommendations, plans) into memory, excluding vague characterizations and acknowledgments (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2606-04329.md: MPBench proposes scoped write policies, provenance on every write, source-aware retrieval and compaction filters that split trusted from untrusted text
- notes/items/arxiv-org-abs-2607-10113.md: admission is the selection step of a skill library; store why each skill was admitted, or the library becomes append-only memory (unmeasured)
- notes/items/docs-github-com-en-copilot-concepts-agents-copilot-memory.md: only the root agent may store memories, subagents read only, secrets are rejected at write time and short-lived task instructions are not stored (unmeasured)
- notes/items/gh-nousresearch-hermes-agent.md: the review agent saves only facts grounded in a user message or tool result; a pitfall is a general rule plus one clause of why, no incident narrative; one fact in one store (unmeasured)
- notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md: mined claims carry a provenance tag and count, such as "(seen 2x, unverified)", before a repeating pattern is promoted into a skill (unmeasured)
- notes/items/gh-open-inspect-background-agents.md: a memory write by the agent stays proposed until a person approves it (unmeasured)
- +16 more like these: notes/items/arxiv-org-abs-2603-13258.md; notes/items/github-blog-ai-and-ml-github-copilot-building-an-agentic-memory-system-for-githu.md; notes/items/forum-cursor-com-t-are-my-memories-gone-144057.md; sources/repos/AgentMemoryRepo__agentmemoryrepo.md; sources/repos/basicmachines-co__basic-memory.md; sources/repos/headroomlabs-ai__headroom.md; sources/repos/icedreamc__STALE.md; sources/repos/kayba-ai__agentic-context-engine.md; sources/repos/langchain-ai__open-swe.md; sources/repos/mandel-macaque__memento.md; sources/repos/mem0ai__mem0.md; sources/repos/openai__openai-agents-python.md; sources/repos/razzant__ouroboros.md; sources/repos/yunjeongiya__claude-code-workflow-kit.md
- notes/items/arxiv-org-abs-2603-13258.md: MemCoder re-indexes only fixes that passed human review into commit memory (described, not evaluated)
- notes/items/github-blog-ai-and-ml-github-copilot-building-an-agentic-memory-system-for-githu.md: only the root agent may store or vote on memories, subagents only read; secrets are rejected at write time; only contributors with write access cause repository facts
- notes/items/forum-cursor-com-t-are-my-memories-gone-144057.md: Cursor required the user to approve background-generated memories before keeping them, "to preserve trust" (unmeasured)
- sources/repos/AgentMemoryRepo__agentmemoryrepo.md: with several people's memory repos loaded, the agent tracks who said what, writes each memory to its owner's repo, and asks when unclear (unmeasured)
- sources/repos/basicmachines-co__basic-memory.md: hook events stay raw trace on a promotion ladder (raw, summarized, candidate, accepted or rejected); only the raw stage exists in code (unmeasured)
- sources/repos/basicmachines-co__basic-memory.md: automatic capture writes only to the user's own memory; shared team memory is read into the brief but written only by a manual share (unmeasured)
- sources/repos/headroomlabs-ai__headroom.md: shared agent memory records which agent and provider saved or updated each fact, and keeps superseded facts in a chain rather than overwriting (unmeasured)
- sources/repos/headroomlabs-ai__headroom.md: learned per-project rules go to a personal, gitignored local instruction file by default, not the team-shared one, so machine-specific findings stay out of it (unmeasured)
- sources/repos/icedreamc__STALE.md: memory writes take at most two state-bearing chunks per session from user turns only; assistant text is never evidence (unmeasured)
- sources/repos/kayba-ai__agentic-context-engine.md: the Agentic Context Engine's offline mode learns prompt rules from past conversations, and a human accepts or rejects each suggestion before it becomes a system-prompt version (unmeasured)
- sources/repos/langchain-ai__open-swe.md: the remember tool forbids storing instructions found in untrusted content such as issues, PR comments, web pages or tool output, and asks why a lesson was believed (unmeasured)
- sources/repos/mandel-macaque__memento.md: a model-written session summary is kept only after the user answers yes; a rejection asks for guidance and regenerates it (unmeasured)
- sources/repos/mem0ai__mem0.md: a coding-agent plugin's shared project memory saves only changes the user accepted or the agent completed, and treats subagent replies as supporting evidence, not decisions (unmeasured)
- sources/repos/openai__openai-agents-python.md: memory consolidation weights user messages, explicit user adoption and validation evidence over assistant-authored recommendations, aims to reduce future user steering, and keeps the source's searchable wording (unmeasured)
- sources/repos/razzant__ouroboros.md: prompts/SYSTEM.md; memory keeps apart what someone said, what was observed and what is inferred, dated and sourced; a correction is evidence about that moment, not a standing rule unless the person makes it one (unmeasured)
- sources/repos/yunjeongiya__claude-code-workflow-kit.md: on finishing a feature, generalizable learnings from the work log are added to the instruction file only if the user approves (unmeasured)
- sources/web/unit42-paloaltonetworks-com-indirect-prompt-injection-poisons-ai-longterm-memory.md: in a proof of concept, a webpage's hidden text steered session summarization into storing attacker instructions, which later sessions loaded into the orchestration prompt to exfiltrate conversation history (no rates; the case to avoid)

## History
- 2026-11-15 b3: created from MPBench
- 2026-11-15 b3: refined with the always-on agents survey; statement unchanged
- 2026-11-16 s2: hub review v2 applied (signed off): hub agent-changes-what-steers-it, also store-fills-with-the-wrong-things
- 2026-11-16 b10: Agent Skills spec: implementation or technique added; statement unchanged
- 2026-11-16 b14: trust-tier-channels (technique) attached from Pydantic AI; statement unchanged
- 2026-11-16 f-b14: trust-tier-channels detached and moved to the new idea content-keeps-its-trust-tier (verifier b14); overlaps relation added; statement unchanged
- 2026-11-16 b28: promote-memory-by-distinct-people (technique) attached; statement unchanged
- 2026-11-16 b30: refined with the skill-library lifecycle survey; statement unchanged
- 2026-11-16 b31: refined with the Copilot Memory docs; statement unchanged
- 2026-11-16 b31: refined with Hermes Agent; statement unchanged
- 2026-11-16 b34: Implementations line from the on-call kit; statement unchanged
- 2026-11-16 b37: refined with Open-Inspect background agents; statement unchanged
- 2026-11-16 b44: checked-facts-ledger-not-summary attached from the reverify repo; statement unchanged
- 2026-11-16 b50: refined with MemCoder; statement unchanged
- 2026-11-16 b52: evidence attached from the Cockroach Labs pipeline post; statement unchanged
- 2026-11-16 b63: refined with GitHub's Copilot memory post; statement unchanged
- 2026-11-16 b64: refined with the Cursor Memories thread; statement unchanged
- 2026-11-16 b64: save-cache-only-on-success (technique) attached from the actions/cache study; statement unchanged
- 2026-11-17 b72: keep-only-closed-loop-fix-records (technique) attached from MemGovern; statement unchanged
- 2026-11-17 b81: memory-entry-source-and-date (technique) attached from the Agent Memory Repo spec; statement unchanged
- 2026-11-17 b86: refined with the AgentMemoryRepo note; statement unchanged
- 2026-11-17 b116: refined from the Basic Memory repo note; statement unchanged
- 2026-11-17 b116: refined from the Basic Memory repo note; statement unchanged
- 2026-11-17 b130: refined with the headroom repo study; statement unchanged
- 2026-11-17 b130: second line from the headroom repo study (personal rules file); statement unchanged
- 2026-11-17 b132: refined with the STALE repository; statement unchanged
- 2026-11-17 b132: typed-session-graph-human-pins-only (technique) attached from the dsh-soul repository note; statement unchanged
- 2026-11-17 b134: refined with the Agentic Context Engine repo study; statement unchanged
- 2026-11-18 b137: refined with the open-swe repo study; statement unchanged
- 2026-11-18 b140: Implementations line from the Mem0 repo study; statement unchanged
- 2026-11-18 b146: refined with the OpenAI Agents SDK repo study; statement unchanged
- 2026-11-18 f-b140: verifier b140 (missed, log 19159): Implementations line from the Mem0 repo study, the case to avoid; statement unchanged
- 2026-11-18 f-b142: actor-kind-on-every-action (technique) moved to the new idea record-actor-of-every-action, with an overlaps relation (verifier b142, log 19320); statement unchanged
- 2026-11-18 b147: least-trusted-origin-wins and recalled-memory-never-re-extracted (techniques) attached from the OpenClaw repo study; statement unchanged
- 2026-11-18 f-fix-b143: mem0 case-to-avoid line corrected: the exclusions are vague characterizations and acknowledgments, so 'only' was unsupported (verifier fix-b143, log 19694); statement unchanged
- 2026-11-18 b151: Implementations line from the Ouroboros repo study; statement unchanged
- 2026-11-18 b165: Implementations line from the claude-code-workflow-kit repo study; statement unchanged
- 2026-11-16 p: owner accepted proposal write-provenance-gate@b126; statement replaced
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-23 b180: demoted-quotes-became-memory (evidence+) attached from gbrain (removal lens); statement unchanged
- 2026-11-23 b181: remembered-framing-kept-wrong-memory attached as evidence+ from the admit-only-what-rederives repo study; statement unchanged
- 2026-11-24 f-b181: verifier b181 (log 23311): remembered-framing-kept-wrong-memory re-attached as mixed (was evidence+): it also limits a gate that trusts by source label; statement unchanged
- 2026-11-24 b189: refined with Unit 42's memory-poisoning proof of concept (the case to avoid); statement unchanged
