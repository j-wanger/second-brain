---
name: Keep the prompt prefix stable so the cache keeps serving it
aliases: [KV-cache stability, append-only context for caching]
kind: principle
parent: keep-loaded-context-small
hubs:
  - {hub: context-budget, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: vary-repeated-context, type: contrasts, why: "variation in templates and phrasing can change the prefix and break caching"}
---
Applied to a long agent loop: keep the prompt prefix byte-stable and the context append-only, with deterministic serialization, so the provider's prefix cache keeps serving it. A change near the top breaks the cache for everything after it.

## Implementations
- notes/items/manus-im-blog-context-engineering-for-ai-agents-lessons-from-building-manus.md: Manus designs its loop around the KV-cache (no timestamp at the top, append-only context, deterministic JSON, manual cache breakpoints), citing $0.30 against $3 per million input tokens cached versus uncached (practitioner rule, unablated)
- notes/items/openai-com-index-better-prompt-caching-for-gpt-6.md: OpenAI's caching guide lists what breaks the prefix (model, tool names, descriptions, schemas and order, output schema, reasoning effort, verbosity, compaction, earlier content); routing hashes the first tokens, tool definitions included

## History
- 2026-11-16 b61: created from Manus's context-engineering post; cache techniques sat under keep-loaded-context-small with no idea stating prefix stability
- 2026-11-16 b66: refined with OpenAI's GPT-6 prompt caching guide; statement unchanged
