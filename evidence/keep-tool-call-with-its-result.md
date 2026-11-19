---
name: Never start the kept tail on a tool result
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When compaction chooses where the kept recent messages start, never start on a tool message, so an assistant tool call is never separated from its tool result.

## Sources
- sources/repos/Qin-sor__agent-context-lab.md: harness/context.py tail-start rule
- sources/repos/earendil-works__pi.md: compaction walks back from the newest entry to keep about 20000 tokens and never cuts at a tool result
- sources/repos/fitchmultz__pi-posthorse.md: the retained tail starts only where every tool call has its result, advancing past whole groups until it fits its budget, else keeping nothing
- sources/repos/langchain-ai__langmem.md: short_term/summarization.py folds older messages into an extended running summary (max_summary_tokens 256) and pulls a trailing tool call's results in with it; unmeasured
- sources/repos/omnara-ai__omnara.md: internal/compaction/planner.go keeps a verbatim recent tail of a quarter of usable input, capped at 20_000 tokens, cut only at ends that do not split a tool call from its result
- sources/repos/pydantic__pydantic-ai.md: cut points keep call and return together
- sources/repos/skeeto__prospero.md: src/compact.cpp keeps the newest 20k tokens verbatim, cut at a message that is not a tool result, so a call keeps its result

## History
- 2026-11-17 b102: created from the agent-context-lab repo note
- 2026-11-17 b122: Sources line from the pi repo note
- 2026-11-17 b125: Sources line added from the Posthorse repo study
- 2026-11-18 b137: Sources line from the langmem repo study
- 2026-11-18 b145: Sources line from the Omnara repo study; statement unchanged
- 2026-11-18 b150: Sources line from the Pydantic AI repo study; statement unchanged
- 2026-11-18 b156: Sources line from the Prospero repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to model-history-changed-only-where-content-enters (consolidation): the proposed idea keep-edited-history-a-valid-transcript failed admission part 2 (a narrower rule on how history the model saw may be changed, all unmeasured): technique on that idea, keeping a necessary history edit a valid record
- 2026-11-19 f-b169: verifier b169 (log 22572): restored to keep-loaded-context-small (technique) beside the other compaction-tail items: a compaction cut-point rule; model-history-changed-only-where-content-enters forbids trimming seen history rather than describing how
