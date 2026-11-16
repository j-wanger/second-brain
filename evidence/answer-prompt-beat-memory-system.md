---
name: The memory system's answer prompt, not its memory, explained its score
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Given the whole conversation and a memory system's chain-of-thought answer prompt, gpt-4.1-mini scored 92.62%, higher than the memory system itself.

## Sources
- notes/items/dev-to-penfieldlabs-we-audited-locomo-64-of-the-answer-key-is-wrong-and-the-judg.md: LoCoMo audit fc-baseline/; vendor authors

## History
- 2026-11-16 b20: created from the LoCoMo audit post
