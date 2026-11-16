---
name: A reviewer takes the prompt, not the reference, as the only authority
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
A reviewer labels each witness test valid, questionable or invalid using the prompt as the only authority; it does not infer requirements from the reference patch and rejects tests asserting behaviour the prompt never asked for.

## Sources
- notes/items/arxiv-org-abs-2610-10619.md: Section 3.2 reviewer agent; an LLM reviewer with unknown precision and no human check

## History
- 2026-11-16 b27: created from TestJack
