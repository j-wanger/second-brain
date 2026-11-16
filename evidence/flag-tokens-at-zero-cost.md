---
name: Flag a call that used tokens but cost zero
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Flag any model call that used tokens but came out at zero cost, naming the pricing key it lacked; stay quiet when the price table says the price is an explicit zero.

## Sources
- notes/items/gh-berriai-litellm.md: zero_cost_diagnostic.py reports missing_pricing_key, pricing_not_applied or cost_calculation_error, with a counter

## History
- 2026-11-16 b21: created from LiteLLM
