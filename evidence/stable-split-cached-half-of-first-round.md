---
name: A stable-first prompt split let a new conversation start half cached
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
After splitting the system prompt into byte-stable leading blocks and one later message of mutable text, the next conversation's first round read 198,797 of 393,676 input tokens from cache instead of 0, on one model.

## Sources
- sources/repos/razzant__ouroboros.md: ouroboros/llm_messages.py; a single measured request on one model and date

## History
- 2026-11-18 b151: created from the Ouroboros repo study
