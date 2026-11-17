---
name: "Prune memory search to the date range the question implies"
kind: technique
attached_to:
  - {to: memory-fit-for-use, as: technique}
---
Have a model infer a date range from the question, or say none applies, and drop stored sessions whose events fall outside that range, padded by two days, before ranking.

## Sources
- notes/items/gh-xiaowu0162-longmemeval.md: src/index_expansion/temp_query_search_pruning.py

## History
- 2026-11-17 b69: created from the LongMemEval repo
