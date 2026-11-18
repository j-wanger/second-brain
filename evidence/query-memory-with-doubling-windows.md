---
name: Query memory with doubling tail windows of the conversation
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
Before updating memory, search the store with tail windows of the conversation that double in size (1, 2, 4 messages and so on), or with model-written hypothetical memories as queries; merge the hits and keep the top 5 by score.

## Sources
- sources/repos/langchain-ai__langmem.md: utils.py get_dialated_windows and extraction.py query_limit default 5; unmeasured

## History
- 2026-11-18 b137: created from the langmem repo study
