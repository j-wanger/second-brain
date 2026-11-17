---
name: "Normalize provider usage to one token tuple before pricing"
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Map each provider's usage shape to one tuple (fresh input, cache read, cache write, output) before pricing, and price cached tokens separately per model.

## Sources
- notes/items/gh-princeton-pli-hal-harness.md: hal/utils/weave_utils.py _normalize_usage over OpenAI, Anthropic and Bedrock; not run

## History
- 2026-11-16 b69: created from the HAL harness repo
