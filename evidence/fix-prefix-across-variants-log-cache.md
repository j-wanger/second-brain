---
name: Keep the prefix identical across compared variants and log cached tokens
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
When comparing context variants, keep the system prompt prefix byte-identical except the part under test, place that part after the stable prefix, and log cached-input tokens per run, so a variant does not also change cache cost.

## Sources
- notes/items/manus-im-blog-context-engineering-for-ai-agents-lessons-from-building-manus.md: the note author's harness proposal

## History
- 2026-11-16 b61: created from Manus's context-engineering post
