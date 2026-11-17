---
name: Normalize, then score exact, substring and token F1 against every gold answer
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Grade short answers by code: normalize text (lowercase, strip punctuation and articles, collapse whitespace), score exact match, substring match and token F1, take the max over gold answers, and use a model judge only for open summaries.

## Sources
- notes/items/gh-hust-ai-hyz-memoryagentbench.md: utils/eval_other_utils.py; strict exact match marks 'label: 43' wrong against '43'

## History
- 2026-11-17 b81: created from the MemoryAgentBench repo
