---
name: Keep the prompt prefix stable so the cache keeps serving it
aliases: [KV-cache stability, append-only context for caching]
kind: principle
parent: keep-loaded-context-small
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: vary-repeated-context, type: contrasts, why: "variation in templates and phrasing can change the prefix and break caching"}
  - {to: model-history-changed-only-where-content-enters, type: overlaps, why: "shared: earlier messages are not edited in place; differs: this one keeps the prefix stable for the cache, that one keeps the agent's record of what happened true"}
---
Applied to a long agent loop: keep the prompt prefix byte-stable and the context append-only, with deterministic serialization, so the provider's prefix cache keeps serving it. A change near the top breaks the cache for everything after it.

## Implementations

- notes/items/arxiv-org-abs-2609-26779.md: any edit to past context forces a re-prefill at 5-6x the cached price
- notes/items/manus-im-blog-context-engineering-for-ai-agents-lessons-from-building-manus.md: Manus designs its loop around the KV-cache (no timestamp at the top, append-only context, deterministic JSON, manual cache breakpoints), citing $0.30 against $3 per million input tokens cached versus uncached (practitioner rule, unablated)
- bound: sources/repos/OpenHands__software-agent-sdk.md: condensation deliberately breaks the prompt cache, argued cheap when done regularly because each rebuild then stays small; the recent half stays verbatim (design rationale, unmeasured)
- sources/repos/opendev-to__opendev.md: docs describe a cached stable prompt part beside an uncached dynamic one, but only a benchmark calls the split composer and the adapter marks only the last user message for caching (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2504-15228.md: SICA appends file edits as diffs and periodically folds them back into the file view to keep the KV cache warm (unmeasured)
- sources/repos/Arize-ai__phoenix.md: Phoenix marks tools and instructions cacheable only for Anthropic; OpenAI and Google cache prefixes automatically (unmeasured)
- notes/items/arxiv-org-abs-2601-06007.md: Don't Break the Cache breaks the prefix on purpose with a random UUID; a token change early in the prompt killed reuse of everything after it
- sources/repos/Aider-AI__aider.md: aider orders chunks stable to volatile (system, examples, read-only files, repo map, history, chat files, current turn, reminder) and marks the stable ones cacheable
- +20 more like these: notes/items/arxiv-org-abs-2601-06007.md; notes/items/openai-com-index-better-prompt-caching-for-gpt-6.md; sources/repos/NousResearch__hermes-agent.md; sources/repos/Qin-sor__agent-context-lab.md; sources/repos/TsinghuaISE__CoACT.md; sources/repos/aerovato__operator-memory.md; sources/repos/anthropics__skills.md; sources/repos/electric-dragon-80000v__pi-cowboy.md; sources/repos/eous__turnstone-memory.md; sources/repos/facebookresearch__context-language-models.md; sources/repos/headroomlabs-ai__headroom.md; sources/repos/kayba-ai__agentic-context-engine.md; sources/repos/langchain-ai__open-swe.md; sources/repos/meridianlabs-ai__inspect_scout.md; sources/repos/nguyenvuthientrang__cliffcompaction.md; sources/repos/nicobailon__pi-subagents.md; sources/repos/razzant__ouroboros.md; sources/repos/rsanayei__Sauron.md; sources/repos/rtk-ai__rtk.md; sources/repos/stanfordnlp__dspy.md
- notes/items/arxiv-org-abs-2601-06007.md: the note infers that mid-session content appended as a new message keeps the cached prefix, while editing the system prompt, tool list or earlier turns breaks it (unmeasured)
- notes/items/openai-com-index-better-prompt-caching-for-gpt-6.md: OpenAI's caching guide lists what breaks the prefix (model, tool names, descriptions, schemas and order, output schema, reasoning effort, verbosity, compaction, earlier content); routing hashes the first tokens, tool definitions included
- sources/repos/NousResearch__hermes-agent.md: Hermes Agent's AGENTS.md calls per-conversation caching sacred, with compression the one allowed break; its scorecard rejects compaction that keeps more text but breaks the cache more often
- sources/repos/Qin-sor__agent-context-lab.md: the study's rule: any prefix rewrite, a volatile system-prompt value or a compaction, pays a cache rebuild, so price cache hits in and compact rarely and fully near the hard limit
- sources/repos/TsinghuaISE__CoACT.md: CoACT compresses each new tool observation once before it enters the trajectory, never rewriting earlier history, to keep prefix-cache reuse (unmeasured in the repo)
- sources/repos/aerovato__operator-memory.md: the memory preamble is rendered once per session and cached by session id so the prefix stays cacheable; mid-session memory edits wait for the next session (unmeasured)
- sources/repos/anthropics__skills.md: prompt-caching.md: keep the system prompt frozen; pass dates, modes and names as message content or a mode tool, never by swapping tools, and serialize tools sorted by name (unmeasured)
- sources/repos/electric-dragon-80000v__pi-cowboy.md: each sub-agent's system prompt is compiled in a fixed order starting with a shared prefix, and the task is sent as the first message, never in the system prompt (unmeasured)
- sources/repos/eous__turnstone-memory.md: never prune or stub old tool results in place, since each edit moves the cache invalidation point forward every turn; append-only injections are cache-safe (unmeasured)
- sources/repos/facebookresearch__context-language-models.md: the agent prompt teaches that an edit forces everything after it to be re-read, so batch compactions into one and be generous in the summary since the tail is re-read anyway (unmeasured)
- sources/repos/headroomlabs-ai__headroom.md: a proxy must forward the bytes it received unchanged outside what a transform edits; re-serializing JSON (separators, ASCII escapes) makes every request miss the cache (unmeasured)
- sources/repos/kayba-ai__agentic-context-engine.md: the Agentic Context Engine marks the trace analyser's large initial prompt (traces plus rule store) as a cache point with a 5-minute TTL so its many turns reuse it (unmeasured)
- sources/repos/langchain-ai__open-swe.md: sender metadata goes in separate messages rather than spliced into a past user message, since editing cached history would change the transcript later calls send (unmeasured)
- sources/repos/meridianlabs-ai__inspect_scout.md: a transcript judge sends the transcript as a cached prefix block and the question as a suffix, so several questions about one transcript reuse the cache (unmeasured)
- sources/repos/nguyenvuthientrang__cliffcompaction.md: compaction runs in an API proxy the agent never sees; the agent's own compaction must be off, since in-place history rewrites break the prefix matching the proxy relies on (unmeasured)
- sources/repos/nicobailon__pi-subagents.md: VISION.md rule: a change must not alter earlier history, the system prompt, or tool definitions and their order; new information is appended (unmeasured)
- sources/repos/razzant__ouroboros.md: prompts/SYSTEM.md; the agent is told a tool-schema load can invalidate the cached prefix before it, so it loads together what the work will need (unmeasured)
- sources/repos/rsanayei__Sauron.md: task-invariant prompt content comes before the criterion text, so the judging loops for sibling criteria of one task share a cacheable prefix
- sources/repos/rtk-ai__rtk.md: a compressing proxy may apply only cache-stable rules to blocks already in the conversation, identical on every turn, since treating a block differently on one turn re-bills the whole prefix
- sources/repos/stanfordnlp__dspy.md: the newer ReAct replays each completed turn as an append-only user, assistant and tool message group, where the older one reformats the whole growing trajectory as one input every iteration (unmeasured)

## History
- 2026-11-16 b61: created from Manus's context-engineering post; cache techniques sat under keep-loaded-context-small with no idea stating prefix stability
- 2026-11-16 b66: refined with OpenAI's GPT-6 prompt caching guide; statement unchanged
- 2026-11-16 b67: refined with the SICA paper; statement unchanged
- 2026-11-16 b67: refined with Don't Break the Cache; statement unchanged
- 2026-11-16 b67: refined with Don't Break the Cache; statement unchanged
- 2026-11-17 b81: history-rewrite-breaks-cache-savings (evidence+) attached from CoACT; statement unchanged
- 2026-11-17 b81: refined with CliffCompaction; cliff-compaction-at-threshold (technique) and cliff-compaction-cheaper-same-score (evidence+) attached; statement unchanged
- 2026-11-17 f-b81: CliffCompaction line cut to the re-prefill cost (verifier b81, log 12320): the threshold trigger is the cliff-compaction-at-threshold technique; cliff-compaction-cheaper-same-score moved to keep-loaded-context-small (log 12327); statement unchanged
- 2026-11-17 b87: refined with the aider repo note; statement unchanged
- 2026-11-17 b88: refined with the Phoenix repo; statement unchanged
- 2026-11-17 b100: refined with the Hermes Agent repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands software agent SDK condenser; statement unchanged
- 2026-11-17 b101: constant-reminder-for-cached-providers (technique) attached from the planning-with-files repo; statement unchanged
- 2026-11-17 b101: ledger-summary-no-free-text (technique) attached from the planning-with-files repo; statement unchanged
- 2026-11-17 b101: constant-timestamps-before-injecting (technique) attached from the planning-with-files repo; statement unchanged
- 2026-11-17 b102: refined with the agent-context-lab repo note; statement unchanged
- 2026-11-17 f-b101: OpenHands SDK condenser line marked bound (verifier b101, log 14574): condensation breaks the cached prefix by design; statement unchanged
- 2026-11-17 b107: Implementations line from the CoACT repo; statement unchanged
- 2026-11-17 b110: refined with the operator-memory repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b118: refined with the pi-context-prune repo study; statement unchanged
- 2026-11-17 b122: refined with the pi-cowboy repo note; statement unchanged
- 2026-11-17 f-b118: pi-context-prune repo line removed (verifier b118: the same rationale from the same repository already sits on keep-loaded-context-small); statement unchanged
- 2026-11-17 m-b119: merge repair: the pi-context-prune repo line f-b118 removed, restored by the union merge, removed again; statement unchanged
- 2026-11-17 b123: Implementations line from the turnstone-memory repo study
- 2026-11-17 b125: refined with the Context Language Models repo study; statement unchanged
- 2026-11-17 b130: refined with the headroom repo study; statement unchanged; reserialized-reply-rewrote-cache and moved-breakpoint-grew-uncached-tail (evidence+), mature-reads-outside-cached-prefix, sort-tools-for-cache, warn-on-volatile-prefix-values and hash-early-prefix-for-drift (techniques) attached
- 2026-11-17 f-b123: overlaps relation to model-history-changed-only-where-content-enters added (verifier b123, log 17175); statement unchanged
- 2026-11-17 b132: quantised-clock-keeps-card-byte-stable (technique) attached from the dsh-soul repository note; statement unchanged
- 2026-11-17 b134: refined with the Agentic Context Engine repo study; statement unchanged
- 2026-11-18 b137: refined with the open-swe repo study; statement unchanged
- 2026-11-18 b140: Implementations line from the Inspect Scout repo study; statement unchanged
- 2026-11-18 b144: refined with the CliffCompaction repo; statement unchanged
- 2026-11-18 b144: refined with the pi-subagents repo; fork-keeps-parent-prefix-instructions-in-task and pin-declared-tool-definitions (techniques), fork-cache-reuse-cut-written-tokens and stage-path-in-system-prompt-recached (evidence+) attached; statement unchanged
- 2026-11-18 b147: prune-after-cache-expiry (technique) attached from the OpenClaw repo study; statement unchanged
- 2026-11-18 b147: refined with the OpenDev repo study; statement unchanged
- 2026-11-18 b151: Implementations line from the Ouroboros repo study; statement unchanged
- 2026-11-18 b153: Implementations line from the Sauron repo study; statement unchanged
- 2026-11-18 b153: Implementations line from the rtk repo study; statement unchanged
- 2026-11-18 b156: nested-instructions-as-later-note (technique) attached from the Prospero repo study; statement unchanged
- 2026-11-18 b157: refined with the DSPy repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
