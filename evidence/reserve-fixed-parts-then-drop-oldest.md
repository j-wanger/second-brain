---
name: Reserve the fixed parts, then drop the oldest messages
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
To fit chat history, reserve the system message, tools, the last user or tool-call sequence, output tokens and a safety buffer; then drop the oldest messages and orphaned tool results, erroring if the reserved parts alone overflow.

## Sources
- sources/repos/continuedev__continue.md: core/llm/countTokens.ts; output reserve min(1000, maxTokens), buffer min(1000, 0.02 of context); unmeasured
- sources/repos/geniesinc__Memora.md: the full-context baseline reserves a 0.3 safety margin plus 10000 tokens of prompt overhead, caps at 200_000 tokens, and fills sessions newest first, cutting the last one turn by turn (unmeasured)
- sources/repos/microsoft__debug-gym.md: debug_gym/llms/utils.py keeps the system message and the first user message, then the newest assistant and tool-result pairs that fit, dropping orphan messages (unmeasured)

## History
- 2026-11-17 b120: created from the Continue repo study
- 2026-11-17 b127: Sources line from the Memora repo study; statement unchanged
- 2026-11-18 b141: Sources line from the debug-gym repo study
