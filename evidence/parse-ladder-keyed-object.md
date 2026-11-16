---
name: Parse model JSON with a ladder ending at the object holding the key
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Parse a model's JSON reply in steps: whole text, fences stripped, widest brace span, then the last object holding the expected key; repair bad escapes and keep each complete item.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: crbench/prompt.py; the note warns that "last JSON object wins" suits scoring but could accept an unintended verdict in a gate (unmeasured)

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
