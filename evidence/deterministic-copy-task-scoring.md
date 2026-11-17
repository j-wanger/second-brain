---
name: Score copy-style long-context tasks without a judge
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Score copy-style long-context tasks deterministically by normalized Levenshtein distance, presence and position of the unique word, word-count delta and a refusal filter; keep an LLM judge only for open answers.

## Sources
- notes/items/gh-chroma-core-context-rot.md: experiments/repeated_words/evaluate_repeated_words.py

## History
- 2026-11-17 b81: created from Chroma's context-rot repo
