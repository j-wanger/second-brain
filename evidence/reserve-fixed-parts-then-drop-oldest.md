---
name: Reserve the fixed parts, then drop the oldest messages
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
To fit chat history, reserve the system message, tools, the last user or tool-call sequence, output tokens and a safety buffer; then drop the oldest messages and orphaned tool results, erroring if the reserved parts alone overflow.

## Sources
- sources/repos/continuedev__continue.md: core/llm/countTokens.ts; output reserve min(1000, maxTokens), buffer min(1000, 0.02 of context); unmeasured

## History
- 2026-11-17 b120: created from the Continue repo study
