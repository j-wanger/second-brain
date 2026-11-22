---
name: "Knowledge moves between layers, both ways"
aliases: [memory paging, eviction with summary]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
  - {hub: store-fills-with-the-wrong-things, role: also}
relations: []
---
Knowledge moves up layers as it proves useful, and detail moves back down when it is no longer needed, leaving a link behind.

## Implementations
- notes/items/arxiv-org-abs-2512-13564.md: memory survey names multi-turn state folding as in-window working memory; GCC beat a folding baseline by 2 to 6 points, suggesting folding without a link back loses detail
- Article: memory moves up and down
- notes/items/arxiv-org-abs-2310-08560.md: MemGPT evicts old messages into a recursive summary, keeps originals in recall storage, pages them back by search
- notes/items/arxiv-org-abs-2508-00031.md: GCC keeps a roadmap, milestone summaries and a full step log on disk; the agent reads back at the resolution it needs (latest summary by default, log on request)
- notes/items/gh-openclaw-openclaw.md: daily notes are indexed for search, not injected, except today's and yesterday's; a scheduled sweep promotes items to curated memory only when score, recall count and query diversity thresholds pass, untrusted candidates excluded (thresholds unmeasured)
- notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md: an append-only lessons file is read at the start of every on-call investigation, and repeated patterns are promoted into a skill (unmeasured)
- notes/items/arxiv-org-abs-2602-20478.md: domain knowledge explained twice is written down: symptom-cause-fix tables distilled from debugging sessions become part of a specialist agent spec (unmeasured)
- notes/items/gh-hkuds-nanobot.md: the memory curator promotes a workflow seen twice into a skill (threshold chosen, unmeasured)
- +5 more like these: notes/items/manus-im-blog-context-engineering-for-ai-agents-lessons-from-building-manus.md; notes/items/anthropic-com-research-components-of-agent-memory.md; sources/repos/akitaonrails__ai-memory.md; sources/repos/anthropics__oncall-kit.md; sources/repos/langfuse__langfuse.md
- notes/items/manus-im-blog-context-engineering-for-ai-agents-lessons-from-building-manus.md: files serve as unlimited external memory, and compression must be reversible: drop a page body but keep its URL, drop a document but keep its path (unmeasured)
- notes/items/anthropic-com-research-components-of-agent-memory.md: four layers, bottom to top: searchable transcripts, agent-written notes, linked wiki pages, and a small injected context; an offline pass can promote notes upward while leaving links behind (unmeasured)
- sources/repos/akitaonrails__ai-memory.md: design proposal: learned memory stays retrieval-only; only broad, durable one- or two-line rules are promoted into the always-loaded file, under a hard cap where admitting one evicts another (unmeasured)
- sources/repos/anthropics__oncall-kit.md: the append-only lessons log is searched by tag, never loaded whole; when a tag gathers 3 same-mechanism entries they are promoted by PR into that class's playbook and replaced by one pointer line (unmeasured)
- sources/repos/langfuse__langfuse.md: a maintenance skill puts each durable convention or recurring pitfall a task reveals into the smallest relevant AGENTS.md or shared skill, keeping the root AGENTS.md concise (unmeasured)

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined with MemGPT; statement unchanged (the summary is the "link left behind")
- 2026-11-15 b2: refined with GCC; statement unchanged; its ablation puts most of the gain on keeping the detailed log and reading it back (69.1 to 75.3), i.e. on the link down, not the summary
- 2026-11-15 b2: refined with the memory survey; statement unchanged; state folding is the downward move without a link, the weaker variant
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-16 s2: hub review v2 applied (signed off): hub context-budget, also store-fills-with-the-wrong-things
- 2026-11-16 b14: triage-doc-lines-after-enforcing (technique) attached from codemyrules; statement unchanged
- 2026-11-16 b14: retire-doc-lines-by-failure-log (technique) attached from codemyrules; statement unchanged
- 2026-11-16 b14: recall-line-to-raw-output (technique) attached from rtk; statement unchanged
- 2026-11-16 b31: refined with OpenClaw; statement unchanged
- 2026-11-16 b34: Implementations line from the test impact analysis post; statement unchanged
- 2026-11-16 b58: refined with Codified Context; statement unchanged
- 2026-11-16 b60: refined with nanobot; statement unchanged
- 2026-11-16 b61: refined with Manus's context-engineering post; statement unchanged
- 2026-11-16 b61: refined with Anthropic's Components of Agent Memory note; statement unchanged
- 2026-11-16 b64: refined with the Cursor Memories thread; statement unchanged
- 2026-11-17 f-b64: Cursor Memories line removed (verifier b64, log 9939): a product migration with no reason given is not knowledge moving between layers as it proves useful; statement unchanged
- 2026-11-17 b81: late-reached-files-to-start (technique) attached from Cursor's semantic search posts; statement unchanged
- 2026-11-17 b111: refined with the ai-memory repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the oncall-kit repo; statement unchanged
- 2026-11-17 b115: debug-heavy-session-cues-doc-update (technique) attached from the Codified Context companion repo; statement unchanged
- 2026-11-18 b138: Implementations line from the langfuse repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
