---
name: Judge each review comment by its expected value
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Score a review comment as P(correct) x saved cost, minus human checking cost, minus P(incorrect) x false-alarm cost. Style comments can have negative value.

## Sources
- notes/items/alignment-openai-com-scaling-code-verification.md: OpenAI's Codex reviewer post

## History
- 2026-11-16 b32: created from OpenAI's code-verification post
