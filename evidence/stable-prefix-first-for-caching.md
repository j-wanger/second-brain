---
name: Order the prompt from most stable to least for caching
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Put fixed instructions first, then slow-changing material, then random samples, then new feedback last, so successive calls share the longest prefix the provider can cache.

## Sources
- notes/items/arxiv-org-abs-2610-03675.md: sec. 2.2; pricing.py bills cache-read tokens separately; no measured saving reported
- notes/items/gh-openclaw-openclaw.md: stable workspace files above a prompt-cache boundary, tool catalogs and per-turn facts below, so the cached prefix stays byte-identical
- notes/items/gh-alexparamonov-pi-subagents-lite.md: a child's prompt puts shared parts (header, environment, project rules) first for caching, its own instructions after; unmeasured
- notes/items/gh-mksglu-context-mode.md: context-mode's pi extension appends per-turn context as a user message at the end, so the system prompt prefix and its cache stay intact
- notes/items/gh-hkuds-nanobot.md: per-turn facts go on the user message in a block tagged metadata only, not instructions; cache benefit inferred
- notes/items/arxiv-org-abs-2601-06007.md: stable system prompt, dynamic values at its end, fixed tool set; stated, not measured
- notes/items/gh-anthropics-claude-agent-sdk-python.md: exclude_dynamic_sections moves working directory, auto-memory and git status from the system prompt into the first user message, keeping the system prompt static and cacheable
- sources/repos/AlexParamonov__pi-subagents-lite.md: second note on the same repo: the per-agent name tag and instructions follow the shared header, environment and AGENTS.md; inherit mode strips the parent's duplicated scaffolding
- sources/repos/dariakryvosheieva__agent-psychometrics.md: batched_extractor.py groups judge features by information level, builds one cacheable prefix per level, sends at most 7 features per call, and runs a level's batches in sequence for cache hits
- sources/repos/langchain-ai__open-swe.md: mda/rt/run_prompt.py orders the system prompt from most-shared to least-shared so a thread's first call can hit a cache another thread wrote; cache TTL 1h since a tool call can outlast 5 minutes; unmeasured
- sources/repos/razzant__ouroboros.md: ouroboros/llm_messages.py; byte-stable governance and identity blocks each go as their own system message, and all mutable text goes in one later notice message, so each round extends the last

## History
- 2026-11-16 b18: created from FrugalEvo
- 2026-11-16 b31: Sources line from OpenClaw; statement unchanged
- 2026-11-16 b36: Sources line from pi-subagents-lite
- 2026-11-16 b53: Sources line from context-mode
- 2026-11-16 b60: Sources line from nanobot; statement unchanged
- 2026-11-16 b67: Sources line from Don't Break the Cache
- 2026-11-16 b67: Sources line from the Claude Agent SDK for Python
- 2026-11-17 b87: refined with a second pi-subagents-lite note; statement unchanged
- 2026-11-17 b121: Sources line from the agent-psychometrics repo study
- 2026-11-18 b137: Sources line from the open-swe repo study
- 2026-11-18 b151: Sources line from the Ouroboros repo study; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to stable-prefix-for-cache (consolidation): orders the prompt so calls share the longest cacheable prefix
