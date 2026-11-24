---
id: agent-memory/1
theme: agent-memory
question: Whether to build memory
status: proposed
ideas:
- memory-index-retrieve-read
- memory-must-beat-raw-history
loose:
- memory-index-retrieve-read
---
**Default:** While the history fits the window, send it whole by default; build a store only if it beats that on the same reader [[memory-must-beat-raw-history]]. Beyond the window, or where cost decides, price the build with its break-even number of uses [[price-build-with-break-even]].
**Why:** While history fits, raw history usually matches or beats memory on accuracy. One memory build cost more than a whole full-context rollout and paid back only after hundreds of questions [[memory-build-pays-back-late]].
**Changes when:** History outgrows the window: memory agents beat full context truncated to a budget on weekly recall [[memory-agents-beat-truncated-full-context]], though the gain depends on the task [[full-context-beat-memory-agents-on-recommending]]. A strong retriever can beat full context even when it fits [[rag-ties-full-context]].

## History
- 2026-11-23: extracted verbatim from themes/agent-memory.md section 1; ideas placed by the principles dry run (review/principles/)
