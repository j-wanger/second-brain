---
name: After summarizing, give the agent a pointer to the full history file
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
When a conversation is summarized, give the agent a pointer to the full chat history file, so it can recover details the summary lost.

## Sources
- notes/items/cursor-com-blog-building-bugbot.md: the dynamic context discovery post; unmeasured
- notes/items/cursor-com-blog-dynamic-context-discovery.md: the post itself, mechanism 2; the note saw an agent drift after compaction with such a pointer in context

- sources/repos/Homy-Xu__MemTrace.md: an offloaded trace stays only as a bounded synopsis plus an opaque reference flagged recall-required before relying on it for a code, test or irreversible decision (unmeasured)
- sources/repos/NousResearch__hermes-agent.md: the summary ends with a footer naming the session search call over archived messages, and demoted tool outputs become one-line stubs with the same pointer
- sources/repos/aisa-group__compaction.md: the full pre-compaction history is saved to a file and the summary ends with a hint to read it for missing details (unmeasured)
- sources/repos/earendil-works__pi.md: history search and read tools after compaction; told not to guess
- sources/repos/mksglu__context-mode.md: src/session/snapshot.ts; each section of the post-compaction resume snapshot is a summary plus a runnable search call into the full session store (unmeasured)

## History
- 2026-11-16 b34: created from the Bugbot post
- 2026-11-16 b59: Sources line from the dynamic context discovery post itself; statement unchanged
- 2026-11-17 b95: Sources line from the MemTrace repo study
- 2026-11-17 b100: Sources line from the Hermes Agent repo study
- 2026-11-17 b111: Sources line from the aisa-group compaction fork repo study; statement unchanged
- 2026-11-17 b122: Sources line from the pi repo note
- 2026-11-18 b142: Sources line from the context-mode repo study; statement unchanged
