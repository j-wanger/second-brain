---
name: Gate benchmark posting and mark it with canary strings
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Keep a benchmark's tasks out of training data by posting them behind a password and marking them with canary strings, and keep private task sets unpublished.

## Sources
- notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md: OpenAI's stated lesson
- conflicts with: models-reproduce-gold-patches

## History
- 2026-11-16 b10: created from OpenAI's SWE-bench posts
