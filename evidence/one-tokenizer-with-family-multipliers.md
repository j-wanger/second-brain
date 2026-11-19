---
name: Count tokens with one local tokenizer and per-family multipliers
kind: technique
attached_to:
  - {to: one-fullness-measure-for-context-actions, as: technique}
---
Count tokens for every model with one fast local tokenizer scaled by a safety multiplier per model family (1.23, 1.18, 1.26), instead of loading each vendor's tokenizer or calling a counting API.

## Sources
- sources/repos/continuedev__continue.md: core/llm/getAdjustedTokenCount.ts, multipliers for Anthropic, Gemini and Mistral; the code says vendor tokenizers are heavy and counting APIs unreliable; unmeasured

## History
- 2026-11-17 b120: created from the Continue repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to one-fullness-measure-for-context-actions (consolidation): builds the one token count every fullness action reads, like calibrate-token-estimates-on-gated-content
