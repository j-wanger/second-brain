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

## History
- 2026-11-17 b102: created from the agent-context-lab repo note
- 2026-11-17 b122: Sources line from the pi repo note
- 2026-11-17 b125: Sources line added from the Posthorse repo study
- 2026-11-18 b137: Sources line from the langmem repo study
