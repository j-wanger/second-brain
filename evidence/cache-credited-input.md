---
name: Cost loading options with cache reads discounted
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Count effective input as new input plus d times cache reads, and report cache writes separately; raw input tokens overstate the cost of a pre-loaded skill sitting in a cached prefix.

## Sources
- notes/items/arxiv-org-abs-2608-14943.md: methods section; d = 0.1 is a sensitivity setting, not a real price; multi-turn tasks use median effective input
- notes/items/openai-com-index-better-prompt-caching-for-gpt-6.md: the note's ledger: record cache reads, cache writes and ordinary input per run, ordinary input being input_tokens - cached_tokens - cache_write_tokens

## History
- 2026-11-16 b30: created from Skill Blocks
- 2026-11-16 b66: Sources line added from OpenAI's GPT-6 prompt caching guide
